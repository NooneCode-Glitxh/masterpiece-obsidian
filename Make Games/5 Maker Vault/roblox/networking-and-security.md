---
description: 'Server authority, remote validation, rate limiting, remote delivery semantics and exploit assumptions; read before adding or reviewing any RemoteEvent/RemoteFunction.'
tags: [roblox]
updated: 2026-12-03
---
# Networking and security

## Recommendations
- Server owns damage, money, inventory, timers, spawns, speed/jump values. Client sends intents ("I want to buy X"), never results ("give me 500 coins").
- Every `OnServerEvent` handler: type-check each argument, check the player's state, check distance/line-of-sight/cooldown, then act. Reject silently (no error message to the exploiter).
- Server logic and secrets live in ServerScriptService/ServerStorage, never ReplicatedStorage or Workspace (exploiters can decompile any replicated script).
- RemoteEvent for gameplay; RemoteFunction only for client->server request/response the client really waits on; never `InvokeClient`.
- Per-player, per-remote rate limit on server for anything that costs CPU, spawns instances, or writes data.
- Keep a `Remotes` list in the project CLAUDE.md with direction + validation rule per remote.

## How-to / examples
Handler skeleton:
```luau
--!strict
local last: {[Player]: number} = {}
local COOLDOWN, MAX_DIST = 0.5, 12

buyRemote.OnServerEvent:Connect(function(player: Player, itemId: unknown)
	if typeof(itemId) ~= "string" then return end
	local now = os.clock()
	if now - (last[player] or 0) < COOLDOWN then return end
	last[player] = now
	local item = Catalog[itemId]                       -- server-side price/table, never client's
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if not item or not root then return end
	if (root.Position - shopPart.Position).Magnitude > MAX_DIST then return end
	if not Wallet.spend(player, item.Price) then return end
	Inventory.grant(player, itemId)
end)
Players.PlayerRemoving:Connect(function(p) last[p] = nil end)   -- no leaked per-player entries
```
(The cooldown table is a standard pattern from DevForum discussion; Roblox docs give no official rate numbers.)

Threat-model questions to ask per feature (from Roblox docs):
1. What if this is called 1,000+ times per second?
2. What is the max legitimate rate?
3. Worst outcome if any parameter is arbitrary?
4. Worst-case resource cost?

UnreliableRemoteEvent for continuously changing data (aim direction, cosmetic state): include a sequence number/timestamp and ignore anything older than the latest handled.

## Gotchas
- Exploiters can fire any remote at any frequency with arbitrary arguments (everything except the implicit first `Player`).
- Exploiters can trigger `Touched` and ProximityPrompt activations from any range or frequency, and take network ownership of their character and unanchored parts: re-validate position/distance on the server.
- Remote argument rules: functions arrive as `nil`; metatables are lost; tables are copied; do not mix numeric and string keys; avoid `nil` holes; instances not replicated to the receiver arrive `nil`; instance/userdata/function table keys get stringified.
- RemoteEvent: reliable and ordered across remotes, but order is when handlers START; a yielding handler does not block the next message. Client traffic over the throttle is delayed, not dropped. Messages fired before a handler is connected are queued with a limit; overflow is discarded with an output error.
- RemoteFunction: one in-flight invoke per thread; ordering vs RemoteEvent is not guaranteed (use one type for related messages or add sequence numbers). `OnServerInvoke` holds only the last assignment. `InvokeClient` can error or yield forever if the client disconnects or returns nothing.
- UnreliableRemoteEvent: payloads over 1,000 bytes may be dropped; over-throttle excess is dropped, not delayed; no handler = discarded immediately.
- Client-side cooldowns/debounces do nothing against an exploiter; they are UX only.
- Device Trust API results do not replace validation; Roblox takes no action on them.
- Server authority model (server simulates, client sends inputs only, client predicts, server corrects) is Roblox's recommendation for competitive shooters/racing/combat; heavier to build than validated intents.

## Related
- [[small-multiplayer-netcode]] — authority, tick rates and lag compensation in general
- [[networking-payloads]] — same validate-every-packet rule in Fabric mods
- [[threat-modeling-lite-for-solo-devs]] — trust boundaries and STRIDE as six questions
- [[rbx-combat-and-hitboxes]] — server-validated hits as the main exploit surface

## Sources
- https://create.roblox.com/docs/scripting/security/security-tactics
- https://create.roblox.com/docs/scripting/events/remote
- https://github.com/ffrostfall/ByteNet (README only: buffer-based networking, Wally or .rbxm, claims better perf than non-buffer libs, no benchmark numbers given; docs at ffrostfall.github.io/ByteNet not read)
- https://github.com/Sleitnick/RbxUtil (lists Comm, Net, TypedRemote, Signal modules)

Default on buffer libraries: do not adopt ByteNet-style libs until the MicroProfiler/network stats show remote bandwidth is the bottleneck ([[performance]]).

Related: [[luau-patterns]], [[data-and-saving]], [[monetization-and-retention]]
