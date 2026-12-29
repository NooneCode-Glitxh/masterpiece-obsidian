---
description: 'How to build the input system (action mapping, rebinding, buffering, coyote time, touch and gamepad parity) in Roblox Luau, Godot 4 GDScript and Unity 6 C# Input System, with APIs, sketches, gotchas and what is shared kit in Roblox. Read when wiring controls.'
tags: [game-logic, input, by-engine, roblox, godot, unity]
updated: 2026-12-03
---
# Input system: by engine

Rules and numbers: [[gl-input-design]].

### Roblox
**Shared kit:** an `Actions` module (action id to key, gamepad and touch bindings), a buffer helper, a touch button layout, a settings screen for sensitivity. **Per game:** the action list and which ones show a touch button. **Quality floor:** works on keyboard, gamepad and phone; a UI text box never triggers gameplay; the server receives only validated intents.

Key APIs (verified): `ContextActionService:BindAction(name, fn, createTouchButton, ...inputTypes)`, `BindActionAtPriority(name, fn, createTouchButton, priority, ...)`, `UnbindAction`, `SetTitle`, `SetImage`, `SetPosition`, `GetButton`. A handler returns `Enum.ContextActionResult.Sink` or `.Pass`; returning nothing counts as Sink. Without a priority the most recently bound action runs first. `UserInputService` (`InputBegan`, `GetGamepadState`, `TouchEnabled`, `LastInputTypeChanged`) from memory, unverified here.
```lua
--!strict
local CAS = game:GetService("ContextActionService")
local lastJumpPressed = -1
CAS:BindActionAtPriority("Jump", function(_, state, _)
	if state == Enum.UserInputState.Begin then
		lastJumpPressed = os.clock()       -- jump buffer: controller checks age < 0.12
	end
	return Enum.ContextActionResult.Pass     -- let default controls still jump
end, true, 2000, Enum.KeyCode.Space, Enum.KeyCode.ButtonA)
```
Gotchas: `gameProcessedEvent` is true when a GUI used the input; check it if you use `UserInputService` instead of CAS. Touch buttons appear only if `createTouchButton` is true; style them with `SetImage`. Roblox exposes no hardware rebind UI, so build a settings screen and save overrides in the profile. Fire remotes on intent, not per frame. Deeper: [[rbx-character-and-camera]], [[ui-and-feel]], [[rbx-ui-frameworks-and-state]], [[networking-and-security]], shared kit [[rbx-reusable-game-kit]].

### Godot 4
`InputMap` (project settings Input Map; actions group many `InputEvent`s), `Input.is_action_pressed / _just_pressed / get_vector`, `_input(event)` and `_unhandled_input(event)`. The docs call `_unhandled_input` the better fit for gameplay since the GUI sees events first; `Viewport.set_input_as_handled()` consumes. `InputMap` changes at runtime are not saved, so store your own mappings (verified in the Inputs tutorial).
```gdscript
# Autoload: Bindings.gd
const SAVE := "user://bindings.cfg"
func apply_override(action: StringName, ev: InputEvent) -> void:
	InputMap.action_erase_events(action)
	InputMap.action_add_event(action, ev)
	var cfg := ConfigFile.new(); cfg.load(SAVE)
	cfg.set_value("bindings", action, ev)   # Objects serialize in ConfigFile
	cfg.save(SAVE)

# Player.gd: buffer
var _jump_buffer := 0.0
func _physics_process(delta: float) -> void:
	if Input.is_action_just_pressed("jump"): _jump_buffer = 0.12
	else: _jump_buffer = maxf(_jump_buffer - delta, 0.0)
```
Gotchas: `is_action_just_pressed` only fires in the frame type you poll it in (physics vs idle), so poll in the same function that uses it; `InputMap.action_add_event` names are from memory and unverified against the docs; use `Input.set_mouse_mode(MOUSE_MODE_CAPTURED)` for FPS look and release it for menus. Gamepad dead zone is per action in the Input Map. Patterns: [[godot4-patterns]], [[godot-ui-and-themes]], [[godot-project-architecture]].

### Unity 6
Use the Input System package: `InputActionAsset` with `InputActionMap`s and `InputAction`s; project-wide actions via `InputSystem.actions` are enabled by default; other maps need `Enable()` (verified in the Actions manual). Action types (Value, Button, PassThrough), phases `started/performed/canceled`, `WasPressedThisFrame()`, `PerformInteractiveRebinding()` and `SaveBindingOverridesAsJson()` are from memory, not on the page I fetched, so check them in the Actions Bindings page.
```csharp
InputAction jump;
float jumpBufferLeft;
void Awake() { jump = InputSystem.actions.FindAction("Jump"); }
void Update() {
    if (jump.WasPressedThisFrame()) jumpBufferLeft = 0.12f;
    else jumpBufferLeft = Mathf.Max(0, jumpBufferLeft - Time.deltaTime);
}
// Rebind: jump.PerformInteractiveRebinding().WithControlsExcluding("Mouse")
//   .OnComplete(op => { op.Dispose(); PlayerPrefs.SetString("binds", actions.SaveBindingOverridesAsJson()); }).Start();
```
Gotchas: the old `Input.GetKey` throws if only the new system is active; update mode (dynamic vs fixed) decides when `WasPressedThisFrame` is true; disable action maps for menus instead of branching in code; `PlayerInput` component is convenient but a plain script scales better. Depth: [[unity-input-and-ui]], [[unity-architecture-patterns]].

## Related
- [[gl-input-design]] — what to build and why
- [[gl-player-by-engine]] — the controller consuming these actions
- [[gl-save-and-load-by-engine]] — where binding overrides are saved
- [[gl-system-and-core-by-engine]] — input context stack and autoloads
- [[godot-to-unity-map]] — Godot to Unity cross-reference
- [[unity-input-and-ui]] — the full Unity Input System note
- [[rbx-character-and-camera]] — ContextActionService binding on Roblox
- [[godot4-patterns]] — Godot input map and event rules

## Sources
- create.roblox.com/docs/reference/engine/classes/ContextActionService (2026-12-03)
- docs.godotengine.org/en/stable/tutorials/inputs/inputevent.html (2026-12-03)
- docs.unity3d.com/Packages/com.unity.inputsystem@1.11/manual/Actions.html (2026-12-03)
