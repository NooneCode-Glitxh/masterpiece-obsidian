---
description: 'Unity Input System setup, interactive rebinding with saved overrides, controller navigation, and the uGUI vs UI Toolkit decision for a game. Read before wiring input or building any menu, HUD or settings screen in Unity.'
tags: [unity, input, ui]
updated: 2026-12-03
---
# Unity input and UI

## Recommendations
- Use the **Input System package**, not `Input.GetKey` (the old Input Manager is marked for deprecation with a console warning in 6.3, per a Catlike Coding tutorial). Set Active Input Handling to **Input System Package (New)** in Player settings; sources disagree on what templates default to (Old, Both, or New), so check each new project. [conflict]
- **Actions, not keys:** define `Move`, `Interact`, `Pause`, `Navigate`, `Submit` once in an Input Actions asset; read them by action. Unity 6 projects have a default actions asset, and project-wide actions arrived in Input System 1.8. [doc via Unity tutorial; 1.8 from forum title, verify]
- **UI choice for a 3D card-table game: uGUI (Canvas)** for HUD and menus, world-space canvases on 3D props, and anything needing Animator/Timeline. Reason: Unity's 6.6 comparison page still lists uGUI as the recommended runtime system and gives it keyframed animation; UI Toolkit is the alternative for large multi-resolution menu sets. [doc, see Gotchas for the contradiction]
- Controller support from day one: every menu navigable with D-pad/stick + Submit/Cancel.

## How-to / examples
**Read an action (generated C# class or asset reference):**
```csharp
[SerializeField] InputActionReference interact;
void OnEnable()  { interact.action.Enable();  interact.action.performed += OnInteract; }
void OnDisable() { interact.action.performed -= OnInteract; interact.action.Disable(); }
void OnInteract(InputAction.CallbackContext c) { /* ... */ }
// polling: if (interact.action.WasPressedThisFrame()) ...   (Godot's is_action_just_pressed)
```
**Rebinding (from the package docs, v1.14.2 page):**
```csharp
InputActionRebindingExtensions.RebindingOperation op;
public void StartRebind(InputAction action) {
    op = action.PerformInteractiveRebinding()
        .WithControlsExcluding("<Mouse>/position")
        .OnComplete(o => { o.Dispose(); Save(); })
        .Start();
}
void OnDestroy() => op?.Dispose();   // uses unmanaged memory, must be disposed
void Save() => File.WriteAllText(path, actions.SaveBindingOverridesAsJson());
void Load() { if (File.Exists(path)) actions.LoadBindingOverridesFromJson(File.ReadAllText(path)); }
```
`RebindingOperation` is nested in `InputActionRebindingExtensions` (namespace `UnityEngine.InputSystem`). Overrides are **not** in `InputActionAsset.ToJson()`, so persist them with those two calls; docs use `PlayerPrefs`, a JSON file under `persistentDataPath` is safer for "state survives". `LoadBindingOverridesFromJson` clears existing overrides unless you pass `false`. [doc]
Also use `WithCancelingThrough("<Keyboard>/escape")` and `WithExpectedControlType()`. [doc]

**Menu navigation checklist (uGUI):** one `EventSystem` with the Input System UI Input Module; set the first selection when a menu opens (`EventSystem.current.SetSelectedGameObject(btn)`); give `Selectable` explicit navigation if auto picks wrong; a visible focus state that is not hover color only. Sizes and focus rules: [[game-menus-and-hud]].

**Which UI system:**
| Need | Pick |
|---|---|
| HUD, pause, settings, shop in a casino | uGUI (works with Animator, Timeline, TextMeshPro) |
| Dealer-table prop screens, in-world signs | uGUI world-space canvas, or render texture on a mesh |
| Custom shader/material on UI | uGUI custom `Graphic` shader; UI Toolkit also listed for this in 6.6 [conflict] |
| Large data-heavy menus, CSS-like styling, SVG icons | UI Toolkit (native SVG in 6.3, data binding, UI Builder) [doc] |
| Editor tools | UI Toolkit |

## Gotchas
- Unity's own pages contradict each other across versions: the 6.1 page says uGUI is recommended for UI positioned and lit in a 3D world; the 6.6 "often used for" table lists world-space UI and custom shaders under UI Toolkit while the runtime row still says uGUI. Re-read the page for the version you ship. [conflict, doc]
- UI Toolkit is under active development; uGUI and IMGUI are stable and rarely updated. [doc] Pick once per project; mixing doubles focus and theming work.
- Rebinding: dispose the operation, exclude `<Mouse>/position`, and block conflicting binds yourself (the API will not).
- Input System callbacks fire in the update mode you set (Dynamic Update default [map]); game logic that reads `performed` from `FixedUpdate` can miss or double fire. Poll in `Update`, apply in `FixedUpdate` if physics needs it.
- `PlayerInput` component with Invoke Unity Events is handy but hides wiring; I'd use action references in code for a solo game. [opinion]
- Keep UI strings ASCII in source unless the font atlas covers them (TextMeshPro atlas misses = squares).
- Hold-to-toggle and remap options are baseline accessibility: [[game-onboarding-and-accessibility]].

## Related
- [[game-menus-and-hud]] — focus states, text sizes, controller vs mouse
- [[game-ui-by-genre]] — tabletop/casino HUD density
- [[unity-architecture-patterns]] — event channels from input to systems
- [[godot-to-unity-map]] — input action mapping row
- [[gl-input-by-engine]] — rebinding and buffering in Roblox and Godot too

## Sources (checked 2026-12-03)
- https://docs.unity3d.com/Packages/com.unity.inputsystem@1.14/manual/ActionBindings.html (rebinding, save/load)
- https://docs.unity3d.com/Packages/com.unity.inputsystem@1.14/manual/index.html (v1.14.2; newer 1.18/1.19 installation pages exist)
- https://docs.unity.com/en-us/engine/current/manual/uitoolkits/ui-system-compare (6.6 table)
- https://docs.unity3d.com/6000.1/Documentation/Manual/UI-system-compare.html (6.1 wording, via search summary)
- https://learn.unity.com/tutorial/6712ae08edbc2a05a71b5446 (Setting up the Input System, via search summary)
- https://catlikecoding.com/unity/hex-map/5-0-0/ (Input Manager deprecation warning, via search summary)
- https://unity.com/blog/unity-6-3-lts-is-now-available (UI Toolkit SVG, testing)
