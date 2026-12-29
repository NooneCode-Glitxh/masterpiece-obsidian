---
description: 'Drop-in NPC brain kit: PathfindingService setup and limits, chase/patrol/attack state machine with line-of-sight, one shared scheduler for many NPCs, server network ownership; read before building enemies, monsters or any moving NPC.'
tags: [roblox, systems]
updated: 2026-12-03
---
# NPC AI and pathfinding

## Recommendations
- Build it as a kit: `NpcKit` takes a Humanoid model plus a config table and a few hooks; nothing in it names a specific monster. Tag NPCs with CollectionService (`Config.tag`) so a new game only adds the tag and a config.
- NPCs are server-simulated: `SetNetworkOwner(nil)` on the NPC's root part (docs: `nil` gives ownership to the server, recommended for gameplay-critical objects). A client-owned NPC can be teleported or made to pass through walls by an exploiter.
- One scheduler loop for all NPCs, each NPC thinks at its own interval, with a per-frame budget. Never one `while true do` per NPC.
- Do not path every frame. Recompute when the target moved more than a threshold or on a timer (0.25-0.5 s), and skip pathing entirely when a straight raycast to the target is clear.
- States are a string-literal union and every transition goes through one function.

## How-to / examples
Pathfinding facts (Creator Docs pathfinding guide, Path class page):
- `PathfindingService:CreatePath(params)` keys and defaults: `AgentRadius` 2, `AgentHeight` 5, `AgentCanJump` true, `AgentCanClimb` false (TrussPart), `WaypointSpacing` 4 (`math.huge` removes intermediate waypoints), `Costs` (material or label to cost; default 1; `math.huge` = impassable; a high finite number like 100 = last resort).
- `path:ComputeAsync(start, finish)` yields and returns nothing; check `path.Status == Enum.PathStatus.Success`. Wrap in `pcall`.
- `path:GetWaypoints()`; `path.Blocked(blockedWaypointIdx)` and `path.Unblocked(idx)` events. Recompute only if the blocked index is ahead of the waypoint you are heading to.
- Limits: 20,000-node search budget (big open maps and mazes can exhaust it), straight-line start-to-finish distance must be at most 3,000 studs, vertical range -65,536 to 65,536, and it fails if the target needs a jump while `AgentCanJump` is false.
- `PathfindingModifier`: anchored non-collidable part over a region, `Label` + a matching `Costs` entry (for example a "Danger" zone), `PassThrough` to path through doors you then open in code. `PathfindingLink`: two Attachments in `Attachment0/1`, a `Label`, cost lower than the alternative; your movement code checks the waypoint label and runs custom logic (jump gap, ladder, vent).
- Deprecated: `FindPathAsync`, `ComputeRawPathAsync`, `ComputeSmoothPathAsync`.
- With streaming on, client-side pathing to unstreamed parts can fail; this is another reason NPCs live on the server.

Kit skeleton (server). State logic is generic; per-game behaviour arrives through config and hooks:
```luau
--!strict
local PathfindingService = game:GetService("PathfindingService")
local RunService = game:GetService("RunService")
local CollectionService = game:GetService("CollectionService")

export type State = "Idle" | "Patrol" | "Chase" | "Attack"
export type Config = {
	tag: string,                  -- CollectionService tag that marks an NPC model
	sightRange: number, sightAngleDeg: number,
	attackRange: number, attackCooldown: number,
	loseTargetAfter: number,      -- seconds without sight before giving up
	repathInterval: number, repathDistance: number,
	thinkInterval: number,        -- seconds between brain ticks per NPC
	maxThinksPerFrame: number,    -- scheduler budget
	agent: {[string]: any},       -- CreatePath params
}
export type Hooks = {
	findTarget: (npc: Model) -> BasePart?,                -- game decides who counts as prey
	onAttack: (npc: Model, target: BasePart) -> (),       -- game decides what an attack does
	patrolPoint: ((npc: Model) -> Vector3?)?,
}
type Brain = {
	model: Model, hum: Humanoid, root: BasePart, state: State, target: BasePart?,
	nextThink: number, lastSeen: number, lastAttack: number, lastPathAt: number, lastGoal: Vector3?,
	waypoints: {PathWaypoint}, wpIndex: number,
}

local NpcKit = {}
local brains: {Brain} = {}
local queueIndex = 1
local cfg: Config, hooks: Hooks

local function canSee(b: Brain, t: BasePart): boolean
	local to = t.Position - b.root.Position
	if to.Magnitude > cfg.sightRange then return false end
	local facing = b.root.CFrame.LookVector
	if facing:Dot(to.Unit) < math.cos(math.rad(cfg.sightAngleDeg / 2)) then return false end
	local rp = RaycastParams.new()
	rp.FilterDescendantsInstances = {b.model :: Instance}
	rp.FilterType = Enum.RaycastFilterType.Exclude
	local hit = workspace:Raycast(b.root.Position, to, rp)
	return hit ~= nil and hit.Instance:IsDescendantOf(t.Parent :: Instance)
end

local function repath(b: Brain, goal: Vector3)
	local path = PathfindingService:CreatePath(cfg.agent)
	local ok = pcall(function() path:ComputeAsync(b.root.Position, goal) end)
	if ok and path.Status == Enum.PathStatus.Success then
		b.waypoints, b.wpIndex = path:GetWaypoints(), 2   -- index 1 is the start
	else
		b.waypoints = {}
	end
	b.lastPathAt, b.lastGoal = os.clock(), goal
end

local function step(b: Brain, now: number)
	local seen = b.target ~= nil and canSee(b, b.target)
	if seen then b.lastSeen = now end
	if b.state ~= "Chase" and b.state ~= "Attack" then
		local t = hooks.findTarget(b.model)
		if t and canSee(b, t) then b.target, b.state, b.lastSeen = t, "Chase", now end
	end
	if b.state == "Chase" or b.state == "Attack" then
		local t = b.target
		if not t or t.Parent == nil or now - b.lastSeen > cfg.loseTargetAfter then
			b.target, b.state = nil, "Idle"; return
		end
		local dist = (t.Position - b.root.Position).Magnitude
		if dist <= cfg.attackRange and seen then
			b.state = "Attack"
			b.hum:Move(Vector3.zero)
			if now - b.lastAttack >= cfg.attackCooldown then b.lastAttack = now; hooks.onAttack(b.model, t) end
			return
		end
		b.state = "Chase"
		if seen then b.hum:MoveTo(t.Position)   -- clear line: skip pathfinding
		elseif now - b.lastPathAt > cfg.repathInterval and (not b.lastGoal or (t.Position - b.lastGoal).Magnitude > cfg.repathDistance) then
			repath(b, t.Position)
		end
		local wp = b.waypoints[b.wpIndex]
		if not seen and wp then
			b.hum:MoveTo(wp.Position)
			if wp.Action == Enum.PathWaypointAction.Jump then b.hum.Jump = true end
			if (wp.Position - b.root.Position).Magnitude < 3 then b.wpIndex += 1 end
		end
	end
end

function NpcKit.start(config: Config, h: Hooks)
	cfg, hooks = config, h
	local function add(m: Instance)
		local hum = m:FindFirstChildOfClass("Humanoid")
		local root = m:FindFirstChild("HumanoidRootPart") :: BasePart?
		if not (m:IsA("Model") and hum and root) then return end
		root:SetNetworkOwner(nil)   -- server owns NPC physics
		table.insert(brains, { model = m, hum = hum, root = root, state = "Idle", nextThink = 0, lastSeen = 0,
			lastAttack = 0, lastPathAt = 0, waypoints = {}, wpIndex = 1 } :: Brain)
	end
	CollectionService:GetInstanceAddedSignal(cfg.tag):Connect(add)
	CollectionService:GetInstanceRemovedSignal(cfg.tag):Connect(function(m)
		for i = #brains, 1, -1 do if brains[i].model == m then table.remove(brains, i) end end
	end)
	for _, m in CollectionService:GetTagged(cfg.tag) do add(m) end

	RunService.Heartbeat:Connect(function()
		local now, done = os.clock(), 0
		local n = #brains
		for _ = 1, n do
			if done >= cfg.maxThinksPerFrame then break end
			if queueIndex > n then queueIndex = 1 end
			local b = brains[queueIndex]; queueIndex += 1
			if b and now >= b.nextThink then
				b.nextThink = now + cfg.thinkInterval
				done += 1
				step(b, now)
			end
		end
	end)
end

return NpcKit
```
Per-game usage: tag the model, call `NpcKit.start({tag="Enemy", sightRange=60, ...}, {findTarget=..., onAttack=...})`. Horror monster = long `sightRange`, `loseTargetAfter` of 6-8 s, a slow `thinkInterval`-driven "investigate last seen position" state added to the union, and a `PathfindingLink` per vent or window. Kit not compiled in Studio; `PathWaypoint.Action` and `Enum.PathWaypointAction.Jump` are not on the pages I read, check the API reference.

Performance, many NPCs:
- Think interval 0.1-0.25 s is plenty; movement continues between ticks because `Humanoid:MoveTo` keeps walking [rule].
- `maxThinksPerFrame` bounds the worst frame; the round-robin index fairly shares it.
- Far-from-players NPCs: raise `thinkInterval` or freeze them (distance check to nearest player) [rule].
- `ComputeAsync` yields, so many NPCs can path in the same frame without blocking; the cost is server CPU. Cache and reuse paths to a static goal.
- Heavy per-NPC logic can move to Parallel Luau under Actors ([[luau-patterns]]); only after the MicroProfiler shows it ([[performance]]).

## Gotchas
- `Humanoid:MoveTo` times out if the target is not reached (a Humanoid docs sample re-issues the call every 6 s); re-issue it each tick rather than relying on one call.
- `Blocked` fires for obstacles you only learn about mid-walk (moving doors, streaming). Treat it as "recompute later", not an error.
- A destination on top of a mesh with no navigable surface fails; snap the goal with a downward raycast first [rule].
- Anchored NPCs cannot have ownership changed (always server); unanchored NPC assemblies share one owner, so set it on the root.
- Do not give NPCs to clients "for smoothness". Smooth them on the client by interpolating a cosmetic copy if needed.
- `PathfindingModifier.PassThrough` only changes the plan; opening the door is your code.

## Related
- [[rbx-combat-and-hitboxes]] — the same hitbox code serves `onAttack`
- [[rbx-sound-and-atmosphere]] — monster proximity audio and stingers driven by NPC state
- [[rbx-reusable-game-kit]] — tag-driven kits and per-game config
- [[performance]] — MicroProfiler tags and per-frame budgets
- [[luau-patterns]] — CollectionService tag pattern, Parallel Luau rules
- [[gl-npc-design]] — state machine vs behavior tree vs utility AI choice
- [[gl-npc-by-engine]] — the same NPC system in Godot and Unity

## Sources (checked 2026-12-03)
- https://create.roblox.com/docs/characters/pathfinding
- https://create.roblox.com/docs/reference/engine/classes/PathfindingService
- https://create.roblox.com/docs/reference/engine/classes/Path
- https://create.roblox.com/docs/physics/network-ownership
- https://create.roblox.com/docs/reference/engine/classes/Humanoid
