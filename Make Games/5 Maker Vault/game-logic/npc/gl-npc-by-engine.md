---
description: 'How to build NPC AI (state machine, perception, pathfinding, spawning) in Roblox Luau with PathfindingService, Godot 4 with NavigationAgent3D and Unity 6 with NavMeshAgent, with sketches, gotchas and the shared Roblox kit split. Read when implementing enemies or bots.'
tags: [game-logic, npc, by-engine, roblox, godot, unity, pathfinding]
updated: 2026-12-03
---
# NPC system: by engine

Design first: [[gl-npc-design]].

### Roblox
**Shared kit:** `NpcBrain` (FSM runner), `Senses` (sight and hearing helpers), `Nav` wrapper around pathfinding with stuck detection, `Spawner` with budgets. **Per game:** NpcDefs, attack effects, spawn tables. **Quality floor:** server-run, NPCs freeze or sleep when no player is near, no lag at spawn, no stuck loops. Do not hand-write a new AI per enemy.

Key APIs (verified in the PathfindingService page): `PathfindingService:CreatePath(params)` with `AgentRadius`, `AgentHeight`, `AgentCanJump`, `Costs`; `path:ComputeAsync(a, b)`; check `path.Status == Enum.PathStatus.Success`; `path:GetWaypoints()`; `path.Blocked` event passes the blocked waypoint index, recompute only if it is ahead of you. `AgentCanClimb`, `WaypointSpacing`, `Humanoid:MoveTo` / `MoveToFinished` (the last two seen in the Humanoid page) and `workspace:Raycast` for sight are from memory or other pages.
```lua
--!strict
local PFS = game:GetService("PathfindingService")
local function chase(npc: Model, hum: Humanoid, target: BasePart)
	local path = PFS:CreatePath({ AgentRadius = 2, AgentHeight = 5, AgentCanJump = true })
	local ok = pcall(function() path:ComputeAsync(npc.PrimaryPart.Position, target.Position) end)
	if not ok or path.Status ~= Enum.PathStatus.Success then return end
	for _, wp in path:GetWaypoints() do
		hum:MoveTo(wp.Position)
		if not hum.MoveToFinished:Wait() then return end  -- timeout: repath
	end
end
```
Gotchas: `MoveToFinished:Wait()` can hang for ~8 s on blocked paths; wrap it with a timeout. Set `npc.PrimaryPart:SetNetworkOwner(nil)` so physics stays on the server (from memory, unverified). Many NPCs: stagger path computes across frames and share paths for groups. Full depth: [[rbx-npc-ai-and-pathfinding]]; round waves: [[rbx-round-and-lobby-system]]; horror loops: [[rbx-genre-horror-asymmetric]], [[rbx-genre-horror-coop]]; perf: [[performance]]; kit: [[rbx-reusable-game-kit]].

### Godot 4
`NavigationAgent3D` (or 2D) on a `CharacterBody3D`, `NavigationRegion3D` with a baked `NavigationMesh`, `NavigationServer3D`. Verified from the docs: set `target_position`; query the path only after the navigation map has synced (defer from `_ready`); call `get_next_path_position()` once per physics frame after checking `is_navigation_finished()`; the agent never moves the parent, your code does; for avoidance set `avoidance_enabled`, feed `velocity`, and move in the `velocity_computed` callback. State machine: a plain `enum` with `match`, or one Node per state.
```gdscript
enum S { IDLE, CHASE, ATTACK }
var state := S.IDLE
func _physics_process(delta: float) -> void:
	match state:
		S.IDLE:   if _can_see(player): state = S.CHASE
		S.CHASE:
			nav.target_position = player.global_position   # throttle with a timer
			if nav.is_navigation_finished(): return
			var dir := global_position.direction_to(nav.get_next_path_position())
			velocity = dir * speed; move_and_slide()
			if global_position.distance_to(player.global_position) < 1.5: state = S.ATTACK
func _can_see(t: Node3D) -> bool:
	var q := PhysicsRayQueryParameters3D.create(global_position + Vector3.UP, t.global_position + Vector3.UP)
	return get_world_3d().direct_space_state.intersect_ray(q).get("collider") == t
```
Gotchas: bake navmesh after level changes; `NavigationAgent` path queries on every frame are expensive, set a repath timer; agents stack on the same point, use avoidance. See [[godot4-patterns]], [[godot-3d-performance]].

### Unity 6
`NavMeshAgent` (`SetDestination`, `remainingDistance`, `pathPending`, `isStopped`), `NavMeshSurface` from the AI Navigation package for baking (class names from memory, unverified against docs). FSM as a class-per-state or an enum switch; `Physics.Raycast`/`OverlapSphere` for senses; `NavMeshObstacle` for doors.
```csharp
public class Chaser : MonoBehaviour {
    [SerializeField] NavMeshAgent agent; [SerializeField] Transform target;
    float nextRepath;
    void Update() {
        if (Time.time >= nextRepath) { agent.SetDestination(target.position); nextRepath = Time.time + 0.25f; }
    }
}
```
Gotchas: `remainingDistance` is unreliable while `pathPending`; bake again after moving geometry; `NavMeshAgent` fights root-motion animations unless you set `updatePosition` deliberately; use `NavMeshAgent` only for enemies that need it (crowds: pooling plus job-based or ECS approaches). Depth: [[unity-architecture-patterns]], [[unity-performance]], [[unity-multiplayer-options]] (host-authoritative NPCs).

## Related
- [[gl-npc-design]] — decision models, perception, director
- [[gl-world-by-engine]] — nav data, zones and spawn volumes
- [[gl-player-by-engine]] — damage entry used by attacks
- [[gl-audio-by-engine]] — footstep noise as a perception source
- [[gl-activities-by-engine]] — waves and objectives driving spawns
- [[rbx-npc-ai-and-pathfinding]] — the full Roblox NPC brain kit

## Sources
- create.roblox.com/docs/reference/engine/classes/PathfindingService (2026-12-03)
- docs.godotengine.org/en/stable/tutorials/navigation/navigation_using_navigationagents.html (2026-12-03)
- Unity AI Navigation names from memory, unverified
