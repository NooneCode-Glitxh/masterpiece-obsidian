---
description: 'How to build the world system (streaming, trigger zones, interactables, day/night) in Roblox with StreamingEnabled, CollectionService and ProximityPrompt, Godot 4 with Area3D and scene loading, and Unity 6 with triggers, Addressables and scenes. Read when building levels or interactables.'
tags: [game-logic, world, by-engine, roblox, godot, unity, streaming]
updated: 2026-12-03
---
# World system: by engine

Design first: [[gl-world-design]].

### Roblox
**Shared kit:** tag-driven behaviors (a `Door`, `Pickup`, `Zone`, `SpawnPoint` module each bound by CollectionService tag), a `WorldClock` driving Lighting, a streaming config. **Per game:** map art, tag placement, clock length, lighting presets. **Quality floor:** StreamingEnabled with the recommended settings, no script that breaks when parts stream out, interactables validated on the server.

Verified from the streaming docs: `Workspace.StreamingEnabled` (set in Studio properties, not in scripts); `StreamingMinRadius` 64 and `StreamingTargetRadius` 1024 are the defaults; recommended `ModelStreamingBehavior = Improved`, `StreamOutBehavior = Opportunistic`, `StreamingIntegrityMode = PauseOutsideLoadedArea`; `Model.ModelStreamingMode` of Nonatomic (default), Atomic, Persistent, PersistentPerPlayer; `Player.ReplicationFocus`; use `WaitForChild` on an Atomic model, not its parts. From memory, unverified here: `CollectionService:GetTagged`, `GetInstanceAddedSignal`, `ProximityPrompt` (`Triggered`, `HoldDuration`, `MaxActivationDistance`), `Lighting.ClockTime`, `workspace:GetPartBoundsInBox` for zones.
```lua
--!strict
local CS = game:GetService("CollectionService")
local function bindZone(part: BasePart)
	local inside: {[Model]: boolean} = {}
	task.spawn(function()
		while part.Parent do
			local now: {[Model]: boolean} = {}
			for _, p in workspace:GetPartBoundsInBox(part.CFrame, part.Size) do
				local m = p:FindFirstAncestorOfClass("Model")
				if m and m:FindFirstChildOfClass("Humanoid") then now[m] = true end
			end
			for m in now do if not inside[m] then print("enter", m.Name) end end
			for m in inside do if not now[m] then print("exit", m.Name) end end
			inside = now; task.wait(0.2)  -- poll rate trades cost against precision
		end
	end)
end
for _, p in CS:GetTagged("Zone") do bindZone(p) end
CS:GetInstanceAddedSignal("Zone"):Connect(bindZone)
```
Gotchas: Touched fires per part and misses fast movers, so polled boxes or Raycast are steadier for zones; streamed-out instances vanish on the client, so client scripts must handle `GetInstanceRemovedSignal`; day/night on the server with replicated `ClockTime` is cheap, per-frame client loops are not needed. Depth: [[performance]], [[rbx-sound-and-atmosphere]], [[rbx-quests-and-progression]], [[rbx-round-and-lobby-system]], kit [[rbx-reusable-game-kit]].

### Godot 4
Nodes: `Area3D` plus `CollisionShape3D` with signals `body_entered` / `body_exited` (set collision layers and masks); `PackedScene` and `ResourceLoader.load_threaded_request` / `load_threaded_get` for async scene loading (from memory); `get_tree().change_scene_to_packed`; groups (`add_to_group`, `get_tree().get_nodes_in_group`) as tags; `WorldEnvironment`, `DirectionalLight3D` driven by a clock; `GridMap` or chunk scenes for streaming.
```gdscript
extends Area3D
signal occupant_changed(count: int)
var _in := {}
func _ready() -> void:
	body_entered.connect(func(b): if b.is_in_group("player"): _in[b] = true; occupant_changed.emit(_in.size()))
	body_exited.connect(func(b): _in.erase(b); occupant_changed.emit(_in.size()))
```
Interactable: a `Node3D` with `interact(by)` method plus a group; the player's ray or area finds the nearest and calls it. Day/night: one `time_of_day` float animating light rotation, `Environment` sky and ambient color. Gotchas: monitoring changes during physics callbacks must be deferred (`set_deferred`); freed bodies still appear in your set unless you erase on `tree_exiting`; threaded loading needs polling. See [[godot4-patterns]], [[godot-project-architecture]], [[godot-3d-performance]], [[moody-3d-look-godot]].

### Unity 6
Triggers: a `Collider` with `isTrigger` and `OnTriggerEnter/Exit`; `Physics.OverlapBox` for polled zones; tags and layers (or a marker component) for lookup; `SceneManager.LoadSceneAsync` additive for chunked levels, Addressables for streamable content (`Addressables.LoadSceneAsync`), `Light` and a `Volume` driven by a clock for day/night; `UnityEngine.Rendering.ReflectionProbe`/Adaptive Probe Volumes for lighting (names from memory, unverified).
```csharp
public class ZoneTrigger : MonoBehaviour {
    public UnityEvent<Collider> Entered, Exited;
    void OnTriggerEnter(Collider c) { if (c.CompareTag("Player")) Entered.Invoke(c); }
    void OnTriggerExit(Collider c)  { if (c.CompareTag("Player")) Exited.Invoke(c); }
}
public interface IInteractable { bool CanInteract(GameObject by); void Interact(GameObject by); string Prompt { get; } }
```
Gotchas: trigger events need a Rigidbody on at least one participant; additive scene loads need a single active scene for lighting; a disabled object does not receive trigger exit, so handle `OnDisable`. Depth: [[unity-architecture-patterns]], [[unity-performance]], [[unity-urp-look-and-psx]].

## Related
- [[gl-world-design]] — rules and data shapes
- [[gl-npc-by-engine]] — nav and spawns use these zones
- [[gl-visual-by-engine]] — lighting and post per zone
- [[gl-audio-by-engine]] — reverb and ambience zones
- [[gl-save-and-load-by-engine]] — persisting world deltas
- [[math-noise-and-procedural-generation]] — procedural layouts
- [[performance]] — StreamingEnabled settings and physics budgets
- [[godot-3d-performance]] — occlusion and visibility ranges for big Godot worlds

## Sources
- create.roblox.com/docs/workspace/streaming (2026-12-03)
- docs.godotengine.org tutorials; Unity manual names from memory, unverified
