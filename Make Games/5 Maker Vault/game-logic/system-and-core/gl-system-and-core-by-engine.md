---
description: 'Core architecture per engine: Roblox (Main boot script, RunService events, BindToClose, config modules), Godot 4 (autoloads, SceneTree, process_mode, change_scene), Unity 6 (bootstrap scene, execution order, Time.timeScale, ScriptableObject config). Read when wiring boot, state, pause or the event bus.'
tags: [game-logic, system-and-core, roblox, godot, unity]
updated: 2026-12-03
---
# System and core by engine

Design rules: [[gl-system-and-core-design]].

## Recommendations
- Few global services, readable boot order, null versions for tests.
- Roblox core is the shared kit: boot, logging, Guard, config loader ([[rbx-reusable-game-kit]]). Per game: config, content, hooks.
- Fixed-step logic; presentation never changes game state.

### Roblox
**Kit vs game.** Kit: `Main.server.luau` boot order, `Log.luau`, `Guard.luau`, `Signal.luau`, `Config` loader, settings screen shell. Per game: `GameConfig.luau` and the hook functions passed to kits. Quality floor: `--!strict`, remotes validated, no work in `RenderStepped` that is not rendering, cleanup on player leave ([[luau-patterns]]).

**Key APIs (verified).**
- `RunService`: `Heartbeat(dt)`, `PreSimulation(dt)`, `PostSimulation(dt)`, `PreRender(dt)`, `PreAnimation(dt)`, `BindToRenderStep(name, priority, fn)` with `Enum.RenderPriority`; `IsServer()`, `IsClient()`, `IsStudio()` ([RunService](https://create.roblox.com/docs/reference/engine/classes/RunService)). The page does not state exact firing order, so check the engine-order diagram in docs before depending on it. Put game logic on the server's `Heartbeat` or timers; client visuals on `PreRender`/`BindToRenderStep` ([[rbx-character-and-camera]]).
- `DataModel:BindToClose(fn)` for shutdown saves; skip in Studio ([[data-and-saving]]).
- `game.PrivateServerId` / `PrivateServerOwnerId` tell standard from reserved from VIP servers (verified).
- Time/tasks: `task.spawn`, `task.delay`, `task.wait` ([[luau-patterns]]). No `Time.timeScale` equivalent: a game-wide pause is a server flag every system checks.

```luau
--!strict
-- Main.server.luau: boot order readable on one screen
local Config  = require(ReplicatedStorage.Shared.GameConfig)
local Log     = require(ServerScriptService.Kit.Log)
local Data    = require(ServerScriptService.Kit.Data)
local Wallet  = require(ServerScriptService.Kit.Wallet)
local Rounds  = require(ServerScriptService.Kit.Rounds)

Log.init(Config.log)
Data.init(Config.data)
Wallet.init(Config.economy, Data)
Rounds.init(Config.rounds, { onRoundEnd = function(winners) end })  -- game hook goes in the function body
```
- State machine: one `state` string and a `transition(to)` function that logs and fires a `StateChanged` signal; round machine in [[rbx-round-and-lobby-system]].
- Event bus: a `Signal` module (custom or `BindableEvent`); client display feeds via one `RemoteEvent` per topic ([[networking-and-security]]).
- Debug: a chat-command or admin-panel module gated by an allow-list of UserIds, server-checked ([[rbx-testing-and-tooling]]).

**Gotchas.** Script `require` of the same ModuleScript from server and client yields separate copies (module state is per VM). `WaitForChild` with no timeout can hang boot. Two scripts assigning `ProcessReceipt` break purchases ([[monetization-and-retention]]). Reserved vs VIP servers behave differently for saving and rounds.

### Godot 4
**Key classes (verified).**
- Autoload: Project Settings, Globals, Autoload; nodes load top-to-bottom before any scene; never free them at runtime; in GDScript access by name, in C# add a static `Instance` ([docs](https://docs.godotengine.org/en/stable/tutorials/scripting/singletons_autoload.html)).
- `SceneTree`: `change_scene_to_file`, `change_scene_to_packed`, `reload_current_scene`, `paused`, `quit`, `create_timer`, `process_frame` / `physics_frame` signals, `call_group` ([docs](https://docs.godotengine.org/en/stable/classes/class_scenetree.html)).
- `Node.process_mode`: INHERIT, PAUSABLE, WHEN_PAUSED, ALWAYS, DISABLED. Set pause menus to ALWAYS or WHEN_PAUSED and `get_tree().paused = true` ([Node](https://docs.godotengine.org/en/stable/classes/class_node.html)).
- Ready order: parent `_enter_tree`, children `_enter_tree`, children `_ready`, parent `_ready`.

```gdscript
# game.gd (autoload "Game")
extends Node
enum S { BOOT, MENU, PLAYING, PAUSED, OVER }
signal state_changed(old: S, new: S)
var state: S = S.BOOT

func go(to: S) -> void:
	if to == state: return
	var old := state; state = to
	get_tree().paused = (to == S.PAUSED)
	Log.info("state %s -> %s" % [S.keys()[old], S.keys()[to]])
	state_changed.emit(old, to)
```
- Autoload order: Log, Config, Events, Save, Game. Keep to a handful ([[godot-project-architecture]] has the autoload test and static-var alternative).
- Fixed step: put logic in `_physics_process`; presentation in `_process`. Hit-stop and slow-mo share one owner of `Engine.time_scale` ([[game-feel]]).
- Debug: a console autoload behind `OS.is_debug_build()`; release exports skip it. Headless boot check: `godot --headless --path . --quit-after 120` and grep for errors ([[godot4-patterns]], [[godot-testing-and-ci]]).

**Gotchas.** Calling `change_scene_to_file` from inside the scene being freed: defer it. Signals into freed nodes error; use `CONNECT_ONE_SHOT` or disconnect on exit. An autoload is not a true singleton and can be instanced twice (docs). `quit()` does nothing on iOS.

### Unity 6
**Key APIs.**
- Execution order: `Awake`, `OnEnable`, `SceneManager.sceneLoaded` (after `OnEnable`, before `Start`), `Start`, `FixedUpdate`, `Update`, `LateUpdate`; the order across different GameObjects is not guaranteed unless set in Script Execution Order ([docs](https://docs.unity.com/en-us/engine/6000.0/manual/scripting/managing-update-order/execution-order)). The page has the full flow only as an image: check it before relying on finer points.
- `Time.timeScale`: 0 pauses frame-rate-independent code; `FixedUpdate` and `WaitForSeconds` stop; scale `Time.fixedDeltaTime` by it if you want constant FixedUpdate counts; use unscaled time for menus ([docs](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/time/timescale)).
- Bootstrap: a first scene holds the service objects and loads the others additively ([[unity-architecture-patterns]]); `[RuntimeInitializeOnLoadMethod]` can create services before any scene (attribute from memory: unverified here).
- Config: `ScriptableObject` tables; they are shared assets, so treat as read-only at runtime.
- Events: C# `event`/`Action` or SO event channels; unsubscribe in `OnDisable`.

```csharp
public sealed class Game : MonoBehaviour {
    public enum S { Boot, Menu, Playing, Paused, Over }
    public S State { get; private set; }
    public event Action<S,S> StateChanged;
    public void Go(S to) {
        if (to == State) return;
        var old = State; State = to;
        Time.timeScale = to == S.Paused ? 0f : 1f;
        Debug.Log($"state {old} -> {to}");
        StateChanged?.Invoke(old, to);
    }
}
```
- Fixed step: `FixedUpdate` for physics/logic that must be stable; interpolate visuals. Project setup in [[unity-6-project-setup]]; input in [[unity-input-and-ui]].
- Debug: `#if UNITY_EDITOR || DEVELOPMENT_BUILD` around cheat commands ([[unity-build-and-ship]]).

**Gotchas.** Awake order between objects is undefined; fetch other services in `Start` or inject them. Static fields persist across Play Mode runs when domain reload is disabled. `Time.timeScale = 0` does not stop `Update`, only time-scaled math. `DontDestroyOnLoad` objects duplicate when the bootstrap scene is reloaded.

## Related
- [[gl-system-and-core-design]] — the why and the rules
- [[gl-system-spec-template]] — spec template
- [[gl-game-project-note-layout]] — matching Rojo, Godot and Unity folders
- [[gl-save-and-load-by-engine]] — save at quit, load at boot
- [[gl-economy-by-engine]] — wallet service wiring
- [[gl-activities-by-engine]] — event bus consumers
- [[rbx-reusable-game-kit]] — shared Roblox core
- [[godot-project-architecture]] — autoloads
- [[unity-architecture-patterns]] — bootstrap scene
- [[godot-to-unity-map]] — concept mapping for a Godot-to-Unity port
- [[godot4-patterns]] — autoload and signal rules it builds on

## Sources
- Roblox RunService: https://create.roblox.com/docs/reference/engine/classes/RunService
- Roblox DataModel: https://create.roblox.com/docs/reference/engine/classes/DataModel
- Godot Autoload: https://docs.godotengine.org/en/stable/tutorials/scripting/singletons_autoload.html
- Godot SceneTree: https://docs.godotengine.org/en/stable/classes/class_scenetree.html
- Unity execution order: https://docs.unity.com/en-us/engine/6000.0/manual/scripting/managing-update-order/execution-order
- Unity Time.timeScale: https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/time/timescale
