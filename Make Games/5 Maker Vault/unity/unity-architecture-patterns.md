---
description: 'Unity code structure for a solo game: MonoBehaviour lifecycle, ScriptableObject data and event channels, avoiding singleton sprawl, a bootstrap scene with additive scenes, prefab variants, plain-C# core logic. Read before writing the first system or when a project gets tangled.'
tags: [unity, architecture, csharp]
updated: 2026-12-03
---
# Unity architecture patterns

## Recommendations
- **Three layers:** plain C# `Core` (rules, RNG, payouts, no `UnityEngine`) -> `Game` MonoBehaviours that call Core and show it -> scene/prefab wiring. Core is unit-testable and ports 1:1 from Godot logic ([[godot-to-unity-map]]).
- **Data in ScriptableObjects**, runtime state in plain classes. Unity's own pitch for the pattern (Ryan Hipple, Unite 2017, Schell Games): systems should be modular, editable and debuggable, and singletons are the crutch to avoid. [doc: talk summary, not rewatched]
- **Serialized references over string lookups:** `[SerializeField] Camera cam;` not `Find("Camera")`.
- Prefer **one Bootstrap scene** that loads everything else additively over `DontDestroyOnLoad` piles.
- One **composition root** (a Bootstrap MonoBehaviour that creates services and passes them in) is "dependency injection lite"; reach for a DI library only if it earns it. [map: my opinion]

## How-to / examples
**Lifecycle order (one object):** `Awake` -> `OnEnable` -> `Start` (before first frame; after every `Awake` of objects loaded together) -> `FixedUpdate` (then physics) -> `Update` -> `LateUpdate` -> `OnDisable` -> `OnDestroy`. Order **between different objects is not guaranteed** for the same event. Do own-setup in `Awake`, cross-object wiring in `Start` or the bootstrapper. [doc: execution order page; the per-object sequence is general knowledge]

**ScriptableObject data:**
```csharp
[CreateAssetMenu(menuName = "Casino/Perk")]
public class PerkData : ScriptableObject {
    public string id; public int cost; [TextArea] public string blurb;
}
```
SO assets are read-only in a built player; do not use them as save data (JSON file in `Application.persistentDataPath` instead). [doc]

**SO event channel (decoupling without singletons):**
```csharp
[CreateAssetMenu(menuName = "Events/Int Event")]
public class IntEvent : ScriptableObject {
    public event System.Action<int> Raised;
    public void Raise(int v) => Raised?.Invoke(v);
}
// publisher:  [SerializeField] IntEvent onPayout;   onPayout.Raise(50);
// subscriber: void OnEnable()  => onPayout.Raised += Show;
//             void OnDisable() => onPayout.Raised -= Show;
```
Use for UI/audio reacting to gameplay. For code-to-code in one system, a plain C# `event` is simpler. Keep Inspector wiring (`UnityEvent`) for designers only. Libraries built on the same idea exist (Unity Atoms, SO-Architecture repos on GitHub), none read in depth here.

**Services without singletons:** a plain class `Wallet` created in Bootstrap and handed to the objects that need it:
```csharp
public class Bootstrap : MonoBehaviour {
    [SerializeField] HudView hud; [SerializeField] SlotMachineView machine;
    void Awake() {
        var wallet = new Wallet(100, new SeededRng(seed: 1234));
        hud.Init(wallet); machine.Init(wallet);
    }
}
```
**Scenes:** `Bootstrap` (services, audio, input) stays loaded; levels load additive:
```csharp
var op = SceneManager.LoadSceneAsync("Casino_Floor", LoadSceneMode.Additive);
op.completed += _ => SceneManager.SetActiveScene(SceneManager.GetSceneByName("Casino_Floor"));
```
(Unity 6 has `Awaitable` for `await`-style code, e.g. `await Awaitable.NextFrameAsync();` [map, verify in your version].)

**Prefabs:** Prefab Variant = Godot inherited scene; Nested Prefab = scene instanced in scene; overrides live on the instance. Keep one prefab per reusable thing (card, chip, dealer) and put its tuning in an SO. [doc: overview]

## Gotchas
- **Singleton `Instance` pattern** is fine for exactly one truly global thing (audio). It hides dependencies and breaks with domain reload off (statics persist). If you use it, reset in `RuntimeInitializeOnLoadMethod`. See [[unity-6-project-setup]].
- `UnityEvent` keeps strong references and runs with Inspector-set targets; C# `event` needs manual unsubscribe or you call into destroyed objects.
- Never compare destroyed Unity objects with `?.` or `??`; Unity overrides `==` null checks only. Use `if (obj)`/`obj != null`. [map, well known]
- `GetComponent` in `Update` allocates nothing but costs; cache in `Awake`. See [[unity-performance]].
- SO instances edited at runtime in the Editor stay changed on disk; builds reset. Clone with `Instantiate(so)` if you mutate it.
- Do not use `SendMessage`/`Find` by name; they break on rename and cost.
- Coroutines die with the object; `WaitForSeconds` respects `Time.timeScale` (use `WaitForSecondsRealtime` for hit-stop recovery). See [[game-feel]].

## Related
- [[unity-6-project-setup]] — asmdef split that enforces Core vs Game
- [[unity-performance]] — pooling and allocation rules for these patterns
- [[godot-to-unity-map]] — autoload/signal/Resource equivalents
- [[game-feel]] — time-scale ownership across systems
- [[gl-system-and-core-design]] — engine-independent boot, state machine and services
- [[godot-project-architecture]] — the Godot counterpart

## Sources (checked 2026-12-03)
- https://unity.com/how-to/architect-game-code-scriptable-objects (Unity article, via search summary)
- Ryan Hipple, "Game Architecture with Scriptable Objects", Unite Austin 2017; slides https://www.slideshare.net/RyanHipple/game-architecture-with-scriptable-objects (via search summary; not opened)
- https://docs.unity.com/en-us/engine/current/manual/scripting/managing-update-order/execution-order (as used in [[godot-to-unity-map]])
- https://hypnobeavermoose.github.io/2024/12/02/game-architecture-using-scriptable-objects-part-1.html (community write-up, listed not read)
