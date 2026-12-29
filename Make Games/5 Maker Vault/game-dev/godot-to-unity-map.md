---
description: 'Concept-by-concept map from Godot 4 (nodes, scenes, signals, GDScript, Resources, autoloads) to Unity (GameObjects, prefabs, events, C#, ScriptableObjects, singletons) for a Godot-to-Unity rebuild. Read before porting or planning the Unity version.'
tags: [game-dev, godot, unity, porting]
updated: 2026-12-03
---
# Godot to Unity map

Rows tagged **[doc]** were checked against Unity/Godot docs; **[map]** are my direct equivalents from general engine knowledge (not fetched), review them before relying on them. Source-side rules: [[godot4-patterns]].

## Recommendations
- Port by **behavior and data**, not line by line: keep the data (card/perk definitions, odds, tuning numbers) as the single source and rebuild the scene structure idiomatically in Unity.
- Move tuning data out of code first (Godot `Resource` `.tres` to Unity `ScriptableObject`), so both engines read the same numbers during the transition (export to JSON from Godot if needed).
- Replace "signal up, call down" with C# `event Action<T>` for code-to-code and `UnityEvent` only where the Inspector should wire things up.
- Keep game logic (rules, RNG, payout math) in plain C# classes with no `MonoBehaviour` so it can be unit-tested outside Unity; GDScript equivalents should be plain `RefCounted`/`Resource` scripts to make the port mechanical.
- Seeded RNG: port RNG and seed handling first and compare outputs, so a ported rule can be verified against the Godot version.

## How-to / examples
| Godot 4 | Unity | Note |
|---|---|---|
| Node | `GameObject` + Components | [map] Unity composes behavior from components on one GameObject; Godot builds it from child nodes |
| Scene (`.tscn`) | Prefab; or Unity Scene for a level | [doc] Prefab = reusable GameObject template with components, values and children, stored as an asset |
| Scene inheritance / editable children | Prefab Variant, Nested Prefab, instance overrides | [doc] overview only; mechanics are on subpages |
| `PackedScene.instantiate()` | `Object.Instantiate(prefab)` | [map] |
| `queue_free()` | `Object.Destroy(go)` | [map] |
| Autoload singleton | static class, `DontDestroyOnLoad` GameObject, or ScriptableObject service | [map] pick the simplest that fits |
| `signal x(a)`; `x.emit(a)`; `x.connect(f)` | `event Action<int> X;` `X?.Invoke(a)`; `X += F;` | [map] unsubscribe in `OnDisable`/`OnDestroy` |
| Inspector-wired signal | `UnityEvent<T>` | [doc] serializable, up to 4 type params, `AddListener`/`Invoke`; targets are strongly referenced; destroyed targets are skipped |
| `@export var hp: int` | `[SerializeField] private int hp;` or `public int hp;` | [map] |
| `@onready var n = $Child` | `[SerializeField] Child n;` assigned in Inspector, or `GetComponentInChildren<T>()` in `Awake` | [map] prefer the serialized reference (no string paths) |
| `class_name X extends Resource` | `class X : ScriptableObject` + `[CreateAssetMenu(...)]` | [doc] SO is a shared data asset; avoids per-instance copies |
| `.tres` saved at runtime | not possible in a built player | [doc] in a standalone build SO assets are read-only; save with JSON/`PlayerPrefs` |
| `_ready()` | `Awake()` (own setup) / `Start()` (needs others) | [map] |
| `_process(delta)` / `_physics_process(delta)` | `Update()` (use `Time.deltaTime`) / `FixedUpdate()` | [doc] physics step runs right after `FixedUpdate` (default simulation mode) |
| `await get_tree().create_timer(t).timeout` | coroutine `yield return new WaitForSeconds(t)` | [map] doc: coroutine resume depends on the yield instruction; tasks resume in Update phase |
| `create_tween()` | no built-in; DOTween / LitMotion (third-party) or coroutines + `AnimationCurve` | [map] choose one package early |
| `AnimationPlayer` | Animator / Timeline | [map] |
| `Input.is_action_just_pressed(&"jump")` | Input System `action.WasPressedThisFrame()` | [map] |
| `Engine.time_scale` | `Time.timeScale` | [map] same hit-stop pattern; use unscaled time for restore (`WaitForSecondsRealtime`) |
| `get_tree().change_scene_to_file()` | `SceneManager.LoadScene` / `LoadSceneAsync` | [map] |
| `Control` + themes | uGUI Canvas or UI Toolkit | [map] decide once; Godot theme tokens map to one style sheet/prefab set |
| `SubViewport` low-res trick | Render Texture on a camera + RawImage / URP render scale | [map] |
| `@rpc` / `MultiplayerAPI` | Netcode for GameObjects, Mirror, Fish-Net, or custom | [map] Godot RPC model has no direct Unity built-in; see [[small-multiplayer-netcode]] |
| `Node.process_mode` | `enabled`/`SetActive`, `Time.timeScale` | [map] |

**GDScript to C# patterns:**
```gdscript
# Godot
class_name Wallet extends Node
signal changed(balance: int)
var _balance := 100
func add(amount: int) -> void:
	_balance = clampi(_balance + amount, 0, 9999)
	changed.emit(_balance)
```
```csharp
// Unity [map]
public class Wallet : MonoBehaviour {
    public event System.Action<int> Changed;
    int _balance = 100;
    public void Add(int amount) {
        _balance = Mathf.Clamp(_balance + amount, 0, 9999);
        Changed?.Invoke(_balance);
    }
}
```
```csharp
// ScriptableObject data (replaces a Godot Resource) [doc: CreateAssetMenu attribute]
[CreateAssetMenu(fileName = "Perk", menuName = "Casino/Perk")]
public class PerkData : ScriptableObject { public string id; public int cost; }
```

## Gotchas
- **Order between objects is not guaranteed in Unity**: you can't rely on the order the same event function (e.g. `Awake`) runs on different GameObjects or on instances of the same script, parent and child included. Use Script Execution Order only between different scripts, or have a bootstrapper initialize in explicit order. Godot's guaranteed "children `_ready` before parent" does not carry over. [doc]
- Coroutine vs async resume order is not guaranteed. [doc]
- `UnityEvent` holds strong refs (keeps targets alive); C# `event` needs manual unsubscribe or you get leaks and calls into destroyed objects.
- SO assets mutated in the Editor at play time persist to disk; in a build they don't. Don't use SO as save data. [doc]
- Prefab data copied per instance when stored on a MonoBehaviour; shared reads belong in a ScriptableObject. [doc, older manual example: 4 MB array x 10 instances = ~40 MB vs ~4 MB]
- GDScript is dynamically typed in places (`Variant`), C# is not: port untyped dictionaries to explicit classes/records, not `Dictionary<string, object>`.
- Godot Y-up in 3D matches Unity Y-up, but Godot forward is -Z and Unity forward is +Z: check imports and camera rigs. [map, verify in the first test scene]
- Godot units and physics tick (60 Hz default) differ from Unity's `Fixed Timestep` (0.02 s default): re-tune physics-dependent feel. [map for Unity default]
- Shaders do not port: Godot shading language to HLSL/Shader Graph by hand (see [[moody-3d-look-godot]] for the effects to rebuild: fog, dither, vertex snap, grain).

## Related
- [[game-dev-resources]] — Godot and Unity docs read for the map
- [[game-feel]] — feel recipes to re-check after the port
- [[unity-6-project-setup]] — version and render pipeline for the target project
- [[unity-architecture-patterns]] — where autoloads and Resources land in Unity
- [[unity-input-and-ui]] — Input System and UI choice on the Unity side
- [[unity-urp-look-and-psx]] — rebuilding the low-fi look in URP
- [[gl-system-and-core-by-engine]] — each core system side by side in Godot and Unity
- [[learning-a-new-tool-fast]] — a plan for getting productive in Unity

## Sources
- https://docs.unity.com/en-us/engine/current/manual/working-with-gameobjects/prefabs (prefab overview)
- https://docs.unity.com/en-us/engine/current/manual/scripting/managing-update-order/unity-events (UnityEvent)
- https://docs.unity.com/en-us/engine/current/manual/scripting/managing-update-order/execution-order (ordering claims; Awake/Start order is only in an image there, not quoted here)
- Unity ScriptableObject manual pages, read through a search summary (docs.unity.com/en-us/engine/6000.0/manual/scripting/get-started/fundamental-unity-types/class-scriptable-object; docs.unity3d.com/520/Documentation/Manual/class-ScriptableObject.html); the direct fetch of the current page 404'd.
- https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html
- https://docs.godotengine.org/en/stable/tutorials/best_practices/scene_organization.html
