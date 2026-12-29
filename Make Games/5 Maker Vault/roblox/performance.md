---
description: 'MicroProfiler workflow, frame budgets, StreamingEnabled settings, physics/humanoid/memory fixes; read before optimizing or when a build stutters or lags.'
tags: [roblox]
updated: 2026-12-03
---
# Performance

## Recommendations
- Measure first: open the MicroProfiler (Ctrl+F6 in Studio/client), find the worst child task, then fix. No blind optimization.
- Frame budget: 16.67 ms for 60 FPS, 8.33 ms for 120. One long frame is a visible stutter even at 60 average.
- StreamingEnabled on for any big map. Start from the Roblox-recommended settings in the table below and tune.
- Anchor everything that does not need simulation; turn off collisions and shadows on small/decorative parts.
- Nothing heavy per frame on Heartbeat/PreRender; spread big work across frames with `task.wait()`.
- Disconnect or destroy anything tied to a leaving player; remove per-player table entries on leave.

## How-to / examples
Tag your own code in the profiler:
```luau
RunService.PreSimulation:Connect(function()
	debug.profilebegin("MyZombieAI")
	-- work
	debug.profileend()
end)
```
MicroProfiler: server capture via Developer Console (Ctrl+F9) > MicroProfiler > Server tab (max 60 frames, max 4 s start delay). Mobile: enable in Settings, open the shown IP:port in a browser (30 frames, add `/90` for more). Ctrl+P pauses in Studio; Ctrl+F searches tasks. Bar colors: orange = worker/script/physics bound, blue = render thread bound, red = GPU wait over 2.5 ms.

Thread meanings: RBX Main (input, humanoids, animation, script resumes), RBX Worker (networking, physics, pathfinding), Render (GPU).

Streaming settings (docs RECOMMENDED tags; Min 64 and Target 1024 are also the defaults):
| Property | Value |
|---|---|
| `ModelStreamingBehavior` | `Improved` (default is `Legacy`) |
| `StreamingIntegrityMode` | `PauseOutsideLoadedArea` |
| `StreamingMinRadius` | 64 |
| `StreamingTargetRadius` | 1024 (must be greater than min) |
| `StreamOutBehavior` | `Opportunistic` (default `LowMemory`) |
| `PredictiveStreamingMode` | opt-in, no doc recommendation; try `Enabled` if respawn/teleport pop-in shows |

Atomic models: `WaitForChild` the model, not its parts. Persistent models: wait for `Workspace.PersistentLoaded`; use sparingly.

Dev Console memory tab: watch LuaHeap (growth = leak), InstanceCount (steady growth = uncollected references), PlaceScriptMemory. Shift+F2 in client shows draw calls (Render Stats). Studio streaming debug: Shift+1 on Network Stats opens the Streaming view.

Cheap wins from the docs: `Humanoid:SetStateEnabled` off for unused states; `AnimationController` for static NPCs; pool respawning NPCs; spawn NPCs only near players; `CastShadow=false` on small/distant parts; same MeshId reused rather than duplicate uploads; `RenderFidelity` Automatic/Performance; Box/Hull `CollisionFidelity` where unnoticeable. Find precise-collision parts with an Explorer filter `CollisionFidelity=PreciseConvexDecomposition`.

## Gotchas
- Streaming only affects Workspace descendants; ReplicatedStorage/ReplicatedFirst models are not streamed or atomic.
- Streamed-out instances are parented to nil, not destroyed; local-only property changes can be lost. Client-created instances are exempt unless parented under a server-created one.
- Client physics only runs in streamed areas, even for Persistent parts; add a replication focus near distant things that must keep simulating.
- Each extra replication focus adds server load (one player with nine foci loads like ten players).
- Equal Min/Target radius leaves no buffer and can cause network pauses.
- A 1024x1024 texture uses 4x the memory of 512x512; docs say most images need at most 512x512.
- Shadows are fully disabled at client quality below 4.
- `updateInvalidatedFastClusters` over 4 ms points at avatar creation/modification.
- Physics steps adaptively at 60/120/240 Hz; fixed mode forces 240 Hz (4 steps per frame).
- Heavy non-data-model compute: Parallel Luau, see [[luau-patterns]]. Docs give no part-count budget; do not invent one.

## Related
- [[responsiveness-and-latency]] — frame budgets and how to measure
- [[roblox-resources]] — MicroProfiler and streaming docs
- [[gl-world-by-engine]] — streaming and trigger zones across engines
- [[eng-measure-first-performance]] — the stack-independent measure-first method

## Sources
- https://create.roblox.com/docs/studio/microprofiler
- https://create.roblox.com/docs/workspace/streaming
- https://create.roblox.com/docs/performance-optimization/improve
- https://luau.org/performance

Related: [[luau-patterns]], [[ui-and-feel]], [[networking-and-security]]
