---
description: 'Server-validated hit detection for melee and ranged combat: raycast vs spatial-query hitboxes, cooldowns, lag compensation options, knockback, and the exploits to design against; read before writing any weapon, ability or damage code.'
tags: [roblox, systems]
updated: 2026-12-03
---
# Combat and hitboxes

## Recommendations
- Ship it as a drop-in kit: config table at the top, weapon stats and damage rules injected (see `CombatKit`), no game-specific names inside.
- The server decides every hit, every damage number and every cooldown. The client sends "I swung/fired at time T aiming at D" and plays effects immediately (instant feel, priority 1).
- Server takes the origin from the character it already knows (HumanoidRootPart or the tool handle), never from the remote payload. Aim direction is the only client-supplied vector, and it is normalised and clamped.
- Pick the cheapest detection that matches the weapon: hitscan gun = one `Raycast`; melee swing = `GetPartBoundsInBox` in front of the character at a few sample times; projectile = server-stepped raycasts per frame; area attack = `GetPartBoundsInRadius`.
- Hit-registration fairness is a trade-off, not a switch. Decide per game: strict server raycast (simple, feels bad under latency), bounded rewind (better, more code), or full prediction with Chickynoid (heavy, boxy character).
- Cooldown lives in server state per player per weapon (`os.clock()` timestamps). Client cooldown bars are UX only.

## How-to / examples
Kit module: `CombatKit` (server). Weapon stats are data you pass in; the kit knows nothing about your game's weapons, remotes or damage rules:
```luau
--!strict
export type WeaponDef = { cooldown: number, range: number, damage: number }
export type Config = {
	maxRange: number,          -- hard cap whatever the weapon says
	cooldownSlack: number,     -- 0.9 = accept shots 10% early for jitter [rule]
	eyeHeight: number,
}
export type Hooks = {
	getWeapon: (Player) -> WeaponDef?,                       -- server-side equipped record
	applyDamage: (attacker: Player, victim: Humanoid, amount: number, at: Vector3) -> (),   -- your one damage path
}

local CombatKit = {}
local CONFIG: Config = { maxRange = 300, cooldownSlack = 0.9, eyeHeight = 1.5 }
local lastFire: {[Player]: number} = {}

local params = RaycastParams.new()
params.FilterType = Enum.RaycastFilterType.Exclude

-- Call from your RemoteEvent handler: CombatKit.fire(player, aim, hooks)
function CombatKit.fire(player: Player, aim: unknown, hooks: Hooks, cfg: Config?)
	local c = cfg or CONFIG
	if typeof(aim) ~= "Vector3" or aim.Magnitude < 0.5 then return end
	local weapon = hooks.getWeapon(player)
	local char = player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not weapon or not root then return end

	local now = os.clock()
	if now - (lastFire[player] or 0) < weapon.cooldown * c.cooldownSlack then return end
	lastFire[player] = now

	params.FilterDescendantsInstances = {char :: Instance}
	local dir = aim.Unit * math.min(weapon.range, c.maxRange)
	local hit = workspace:Raycast(root.Position + Vector3.new(0, c.eyeHeight, 0), dir, params)
	if not hit then return end
	local model = hit.Instance:FindFirstAncestorOfClass("Model")
	local hum = model and model:FindFirstChildOfClass("Humanoid")
	if hum and hum.Health > 0 then hooks.applyDamage(player, hum, weapon.damage, hit.Position) end
end

function CombatKit.forget(player: Player) lastFire[player] = nil end   -- wire to PlayerRemoving

return CombatKit
```
The origin is server-known (root position), the aim is clamped, cooldown is server state. Wiring per game (three lines): `fireRemote.OnServerEvent:Connect(function(p, aim) CombatKit.fire(p, aim, hooks) end)`. Not compiled in Studio.

Raycast facts (docs): `Workspace:Raycast(origin, direction, params)`, direction length = ray length, max 15,000 studs; result is `nil` or has `Instance`, `Position`, `Distance`, `Material`, `Normal`; `RaycastParams` has `FilterType`, `FilterDescendantsInstances`, `IgnoreWater`, `CollisionGroup`; `BasePart.CanQuery = false` removes a part from casts. WorldRoot also has `Spherecast`, `Blockcast`, `Shapecast` for fat rays.

Melee hitbox with a spatial query:
```luau
--!strict
local overlap = OverlapParams.new()
overlap.FilterType = Enum.RaycastFilterType.Exclude
overlap.MaxParts = 32                       -- cap the work per swing

local function swing(char: Model, reach: number, width: number): {Model}
	local root = char:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not root then return {} end
	overlap.FilterDescendantsInstances = {char :: Instance}
	local box = root.CFrame * CFrame.new(0, 0, -reach / 2)
	local parts = workspace:GetPartBoundsInBox(box, Vector3.new(width, 5, reach), overlap)
	local seen: {[Model]: boolean}, hits: {Model} = {}, {}
	for _, part in parts do
		local m = part:FindFirstAncestorOfClass("Model")
		if m and not seen[m] and m:FindFirstChildOfClass("Humanoid") then
			seen[m] = true; table.insert(hits, m)   -- one hit per target per swing
		end
	end
	return hits
end
```
`GetPartBoundsInBox(cframe, size, overlapParams)`, `GetPartBoundsInRadius(position, radius, overlapParams)` and `GetPartsInPart(part, overlapParams)` are all documented; OverlapParams fields: `MaxParts`, `FilterType`, `FilterDescendantsInstances`, `CollisionGroup`, `RespectCanCollide`, `BruteForceAllSlow`, `Tolerance`. Run the query at the animation's hit frames (an animation marker via the AnimationTrack marker signal, or a timer), not on every Heartbeat, and keep a per-swing `hitSet` so one swing hits one target once.

Lag compensation, the options in increasing cost:
1. **None.** Server raycast at arrival time. The target has moved by `latency` since the shooter saw them. Fine for slow melee, PvE, and games where players are far apart.
2. **Client reports the target it hit, server checks plausibility.** Client sends `targetId` + the hit position; server accepts only if the target's current server position is within a tolerance sphere of what the client claims and the line of sight (`Raycast` from server-known origin to claimed point) is clear. Tolerance scales with the target's speed and the shooter's ping. Community-standard hybrid [DevForum threads below, opinion, not official].
3. **Server rewind.** Record `{t, position}` per player each Heartbeat in a ring buffer (about 1 s). On a shot, rewind targets to `now - latency - interpolation` and test the ray against simple shapes in Lua (sphere or capsule per target):
```luau
--!strict
local function raySphere(origin: Vector3, dir: Vector3, center: Vector3, r: number): boolean
	local oc = origin - center
	local b = oc:Dot(dir)                 -- dir must be a unit vector
	local c = oc:Dot(oc) - r * r
	local disc = b * b - c
	return disc >= 0 and (-b - math.sqrt(disc)) >= 0
end
```
Cap the rewind (for example 200-250 ms) [rule] so a player with a lying ping cannot shoot into the past. The SecureCast author states the key limit: `GetServerTimeNow()` gives one-way latency only, Roblox's client interpolation buffer is separate (they estimate 80-100 ms) and they did not account for it. Treat rewind numbers as tuned-by-playtest, not derived.
4. **Full server-authoritative character** with client prediction and rollback: Chickynoid (`github.com/easy-games/chickynoid`, MIT). Lists server-authoritative movement, prediction with rollbacks, rayscan and projectile weapons with server hit detection and lag compensation; your character is a box, it does not replace what Humanoids do, last push I saw was May 2024, and a thread reports 60 players on a terrain map was too slow. Evaluate before committing.

Projectiles: step on the server per frame with a raycast from last to current position (so fast projectiles do not tunnel); clients render a cosmetic copy. FastCast (EtiTheSpirit) is the long-standing module for this; its author no longer maintains it and FastCast2 is a community continuation. In FastCast 11.x destroy cosmetic bullets in `RayTerminating`, not `RayHit`, because only the former fires on every end of the cast.

Knockback and damage:
- `Humanoid:TakeDamage(amount)` is the documented damage method (it respects ForceFields). Route every source through one `Damage.apply` so blocks, armor, team checks and kill credit live in one place.
- Player characters are simulated by their client (network ownership). Setting velocity on the server for a client-owned character may not behave; common fixes are firing a remote to the victim's client to apply the impulse, or briefly `SetNetworkOwner(nil)` on the root part. I did not verify either against current docs; test in Server & Clients mode first.
- NPC knockback is easy because the server owns them: see [[rbx-npc-ai-and-pathfinding]].

## Gotchas
- Never trust a client-sent origin, damage, weapon name, or "hit" boolean. Exploiters can fire any remote at any rate with any arguments ([[networking-and-security]]).
- `Touched` hitboxes are exploitable and flaky (exploiters can trigger them from any range); use queries at defined frames instead.
- A raycast on the client can miss parts that have not streamed in; imposter/streamed-out models cannot be hit. Validate on the server, which has everything.
- Raycast filters hold instances; a destroyed character left in `FilterDescendantsInstances` is harmless but rebuild the list per cast if it changes.
- `Humanoid` death while you iterate: re-check `Health > 0` right before applying damage, and apply once per kill (guard with a `credited` flag) to avoid double kills and double rewards.
- Hitstop, camera shake and sound belong to the client and should fire on the swing input, not on the server's confirmation ([[game-feel]]).
- Do not run per-hit work in a loop over `Players:GetPlayers()` for every projectile; use spatial queries so cost scales with what is near.

## Related
- [[rbx-reusable-game-kit]] — where CombatKit sits and what stays per game
- [[rbx-character-and-camera]] — sprint, input binding and shake that surround combat feel
- [[rbx-npc-ai-and-pathfinding]] — enemies that take damage and attack with the same hitbox code
- [[networking-and-security]] — remote validation skeleton and rate limiting
- [[performance]] — spatial query and per-frame cost budgets
- [[game-feel]] — hit-stop and feedback recipes (Godot, but the timings carry over)
- [[gl-player-design]] — engine-independent health, damage and respawn design
- [[math-geometry-collision-and-grids]] — overlap and raycast math for hitboxes

## Sources (checked 2026-12-03)
- https://create.roblox.com/docs/workspace/raycasting
- https://create.roblox.com/docs/reference/engine/classes/WorldRoot
- https://create.roblox.com/docs/physics/network-ownership
- https://devforum.roblox.com/t/securecast-server-authoritative-projectiles-with-lag-compensation-multi-threading-and-more/2546164
- https://github.com/easy-games/chickynoid and https://devforum.roblox.com/t/chickynoid-server-authoritative-character-replacement/1660558 (search summaries only, repo not opened)
- https://devforum.roblox.com/t/making-a-combat-game-with-ranged-weapons-fastcast-may-be-the-module-for-you/133474 (search summary only)
- https://weenachuangkud.github.io/FastCast2 (existence only)
