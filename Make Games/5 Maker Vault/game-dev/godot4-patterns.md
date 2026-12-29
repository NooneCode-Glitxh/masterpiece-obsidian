---
description: 'Godot 4 scene composition, signals vs calls, autoload rules, typed GDScript, Resources, input, headless CLI and export gotchas. Read before writing or reviewing any Godot 4 code.'
tags: [game-dev, godot]
updated: 2026-12-03
---
# Godot 4 patterns and gotchas

## Recommendations
- Scene = self-contained unit. It owns its data; anything external is injected by the parent. Siblings never reference each other; the common ancestor wires them.
- **Signal up (past-tense name: `item_collected`, `hand_dealt`), call down.** Signals report behavior; calls/Callables start it.
- Autoload only if the system (1) tracks all its own data, (2) must be globally reachable, (3) works in isolation. A system that modifies other systems' data is a normal script/scene, not an autoload.
- Static typing everywhere. Project Settings > Debug > GDScript (Advanced Settings on): enable `UNTYPED_DECLARATION`; also enable Text Editor > Completion > Add Type Hints.
- Data as custom `Resource` (`.tres`), not hardcoded dictionaries.
- Gameplay input in `_unhandled_input()` (GUI gets first pick); polling in `_process`/`_physics_process` via `Input` singleton.
- Kinematic/transform work in `_physics_process`; things that must update every rendered frame in `_process`.
- Tweens: `create_tween()` on the node (bound, auto-killed when node freed).
- See [[game-feel]] for juice numbers, [[small-multiplayer-netcode]] for `@rpc` and tick loops, [[godot-to-unity-map]] when porting.

## How-to / examples
**Dependency injection (docs list 5 ways; prefer 1 and 3):**
```gdscript
# parent
$Child.item_collected.connect(_on_item_collected)      # signal up
$Child.on_confirm = some_object.method_name            # Callable property (child calls on_confirm.call())
$Left.target = $Right.get_node("Receiver")             # ancestor wires siblings
```
**Warn about missing external dependency in the editor** (tool script):
```gdscript
@tool
extends Node
@export var target: Node
func _get_configuration_warnings() -> PackedStringArray:
	return [] if target else ["target must be assigned"]
```
**Main tree shape (docs):** `Main` > `World` (Node2D/Node3D, swap children to change levels) + `GUI` (Control). A GUI must be an autoload, part of World, or a direct child of root, or it is deleted on `change_scene_to_file()`.

**Typed GDScript:**
```gdscript
var scores: Array[int] = [10, 20]
var costs: Dictionary[String, int] = {"apple": 5}     # typed Dictionary, 4.4+
for name: String in names: pass                       # typed loop var, 4.2+
@onready var timer: Timer = $Timer                    # error surfaces at scene load
```
**Resource data:**
```gdscript
class_name CardData extends Resource
@export var id: StringName
@export var cost: int = 0          # every _init param/export needs a default or the Inspector can't create it
```
**Input action names:** use `&"jump"` StringName literals. `Input.get_vector(neg_x, pos_x, neg_y, pos_y)` limits length to 1 and applies a circular deadzone; `Input.get_axis(neg, pos)` for 1D.

**Headless / CLI (verified flags):**
```
godot --headless --path . --import
godot --headless --path . --check-only -s res://scripts/foo.gd
godot --headless --path . --quit-after 120          # N main-loop iterations then exit
godot --headless --path . --export-release "Windows Desktop" build/game.exe   # preset name quoted; dir must exist
godot --headless --fixed-fps 60 --quit-after 600 ... # fixed frame rate, no real-time sync (docs); good for soak/autoplay runs
```
`--headless` = `--display-driver headless --audio-driver Dummy`; required for exports on CI without GPU. `--export-debug` implies `--import`.

## Gotchas
- **Unknown CLI args are silently ignored.** A typo'd flag looks like a pass.
- `as` cast returns `null` silently on type mismatch (objects); use `is`/`assert()` when it matters. Built-in-type cast failures do error.
- `@export` + `@onready` on one variable: `@onready` overwrites the export (`ONREADY_WITH_EXPORT` is an error by default; leave it on).
- Callables can't be called as `x(arg)`; use `x.call(arg)`.
- Lambdas capture locals **by value at creation**; reassigning outer var later is not seen (arrays/dicts/objects are shared by reference). Reassigning a captured local inside the lambda only shadows it (`CONFUSABLE_CAPTURE_REASSIGNMENT`).
- Signal declared args are not enforced: emitting a different arg count is allowed, so keep emits consistent.
- `await` on a non-signal/non-coroutine returns immediately. Reading a coroutine's return value without `await` is an error.
- Inline `set:`/`get:` run even for access inside the class; writing the property's own name inside its setter hits raw storage (no recursion). Initializers bypass the setter.
- `Array[Node2D]` is not assignable to `Array[Node]`; use `assign()`. Typed collections can't nest (`Array[Array[int]]` disallowed). Enums are plain `int` (no value check).
- Prefer typed math: `floorf()`, `clampi()`, `maxf()` over untyped `floor()`/`clamp()` (except `Color.clamp()`).
- Tween: after finishing or `kill()` it is invalid; make a new one per play. Two tweens on the same property: the newest wins. Tweens run after all nodes in the frame. Default pause mode `TWEEN_PAUSE_BOUND`. Infinite loops with zero duration get stopped.
- Child `_ready()` runs before the parent's `_ready()` (leaves first). `_init()` has no tree access.
- `_input`/`_physics_process` events: scene-tree nodes receive input events bottom-of-tree first (reverse depth-first). `InputMap` runtime changes are not saved; store remaps yourself.
- `Input.is_action_just_pressed` is true only on the frame/physics tick of the press and is tied to whichever of the two is running; it can be true even if the key is already released; keyboard ghosting can make it false.
- `export_presets.cfg` is safe to commit. `.godot/export_credentials.cfg` holds secrets: do not commit, copy by hand to new machines. Export All fails if any preset lacks an Export Path. Dot-files/folders are never exported.
- `Resource` inner classes (`class Foo` inside a script) don't serialize correctly. A loaded resource is shared by reference: two nodes with the same `.tres` mutate the same object (see Resource docs; `duplicate()` not covered on that page, check the class reference before relying on it).
- `NATIVE_METHOD_OVERRIDE` is an error by default: don't shadow engine methods.
- Godot 3 names to never write: `yield`, `instance()`, `pause_mode`, `Tween` node, `setget`, `SCREEN_TEXTURE`, `KinematicBody`.

## Related
- [[windows-gotchas]] — shell quoting for the headless CLI
- [[game-dev-resources]] — stable-docs lookup rules and vetted sources
- [[gl-system-and-core-by-engine]] — core boot and state machine in Godot next to Roblox and Unity

## Sources
- https://docs.godotengine.org/en/stable/tutorials/best_practices/scene_organization.html
- https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/static_typing.html
- https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/gdscript_basics.html
- https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html
- https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html
- https://docs.godotengine.org/en/stable/classes/class_tween.html
- https://docs.godotengine.org/en/stable/classes/class_input.html
- https://docs.godotengine.org/en/stable/classes/class_engine.html
- https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html
- https://docs.godotengine.org/en/stable/tutorials/inputs/inputevent.html
- https://docs.godotengine.org/en/stable/tutorials/best_practices/godot_notifications.html
