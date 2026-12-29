---
description: 'Godot 4 project architecture past the basics: folder layout at scale, autoload test, static vars vs autoloads, custom Resources as data (items/perks) and their sharing traps, preload vs load, version-control files. Read before laying out a new project or when a codebase starts tangling.'
tags: [game-dev, godot]
updated: 2026-12-03
---
# Godot project architecture

Goes deeper than [[godot4-patterns]] (scene/signal/typing rules). Versions: stable docs are 4.7 (4.7.2 released 2026-08-18); pin 4.6 or 4.7.1 in your own project.

## Recommendations
- A good default layout: feature folders (`scenes/<feature>/feature.tscn + feature.gd`), autoloads as small services (`SceneManager`, `SFX`, `Settings`, `Run`), data as `Resource` `.tres`, signals up / calls down, static typing, no magic numbers. One responsibility per script, one main node per scene.
- `export_presets.cfg` committed; `.godot/` ignored.

## How-to / examples
**Autoload test (docs, `autoloads_versus_regular_nodes`).** The docs' three costs of a global manager: global state (one bug breaks every caller), global access (bug source could be anywhere), global allocation (pool sized for the whole game). Use an autoload only when the system manages its own information and does not reach into other objects' data (their examples: quest or dialogue system). For a card-table game: `Settings`, `SceneManager`, a save service qualify; "perk effects that edit the wallet" do not, they are nodes/resources the table scene wires.

**Static instead of autoload (4.1+).** `static func` + `class_name` gives a helper library with no instance; `static var` shares data across instances. Static funcs cannot touch member vars or `self`.
```gdscript
class_name Odds
static var house_edge: float = 0.027
static func payout(bet: int, mult: float) -> int:
	return roundi(bet * mult)
```

**Per-scene audio instead of a global pool.** Docs' own example: a scene keeps the `AudioStreamPlayer`s it needs rather than a global `Sound` manager. A common `SFX` autoload (pooled, pitch variance) is a deliberate exception that owns only its own players; keep it that way ([[godot-audio]]).

**Custom Resources as content (perks, cards, chips).**
```gdscript
class_name PerkData extends Resource
@export var id: StringName
@export var title: String
@export var cost: int = 0
@export var icon: Texture2D
@export var effects: Array[PerkEffect] = []     # PerkEffect is another Resource subclass
```
Every `_init` param needs a default or the Inspector cannot create it (docs). Content = one `.tres` per perk under `data/perks/`; a `PerkCatalog` autoload or static func loads the folder with `DirAccess.get_files_at()` + `load()`. Never use inner classes for Resources: the `.tres` stores the script path, an inner class does not serialize its properties (docs warning).

**Sharing trap.** A `load()`ed resource is cached and shared: two owners mutate one object. Runtime state (stack count, cooldown left) must not live on the shared `.tres`.
- `resource.duplicate()` is shallow: nested Arrays, Dictionaries and Resources stay shared. `duplicate(true)` copies nested containers; nested Resources only if local (no path or scene-local path). `duplicate_deep(mode)` exists in the 4.7 docs (`DEEP_DUPLICATE_NONE` / `INTERNAL` (default) / `ALL`); the page gives no "since" version, so check your editor before using it in a 4.6 project.
- `resource_local_to_scene = true` duplicates the resource per scene instance; override `_setup_local_to_scene()` for per-copy setup.
- Better: keep immutable definition (`PerkData`) separate from a plain `RefCounted` runtime object (`PerkState` with `data: PerkData`, `stacks: int`). The save stores ids and numbers only ([[godot-save-systems]]).
- Custom resource properties do not emit `changed` on their own; add a setter that calls `emit_changed()` if UI listens.

**preload vs load (docs `logic_preferences`).** `preload` is a constant resolved when the script loads (good for scenes the script always spawns, gives autocompletion). `load()` at runtime can hitch mid-gameplay: load during a transition. Do not give `@export` vars a `preload()` default; the scene file overwrites it and the preload is wasted. `const X = load(...)` is an error.
**Set properties before `add_child()`** (docs): setters can be slow once in the tree; matters for procedural spawning (card decks, chip stacks).

**Folder layout that scales (feature-first).**
```
addons/            third-party only (docs: even non-plugin assets)
autoload/          services
scenes/<feature>/  table/ shop/ perks/  scene + script + its exclusive resources
ui/components/     shared widgets, theme.tres
data/              perks/ chips/ *.tres  (content as files)
systems/           plain scripts: rng, odds, save
assets/            art/ audio/ fonts/ shaders/ models/
dev/ tools/        autoplay.gd, verify scripts
```
Community alternative worth stealing (abmarnie, MIT): prefix a scene's exclusive resources with the scene name so search finds them together; move/rename files inside the editor so references update; limit scene inheritance to one level (mostly imported `.glb`/`.blend`); inline scenes used once.
`snake_case` for files/folders avoids case-sensitivity breakage after export (docs). Empty `.gdignore` in a folder stops import and hides it (and `load()` can no longer reach it): use for `docs/`, `raw_art/`, Blender sources.

**Version control (docs, 4.1+).** Ignore `.godot/` and `*.translation`. Set `core.autocrlf input` on Windows or let the editor write `.gitattributes` (Project > Version Control > Generate Version Control Metadata) which forces LF. Use Git LFS for `.glb/.png/.ogg` before the first commit of them. 4.6 stores Unique Node IDs in scenes: re-save via Project > Tools > Upgrade Project Files so refactors keep references.

## Gotchas
- An autoload is not necessarily a singleton and is reachable as `get_node("/root/Name")`; it loads as a child of root regardless of which scene you run (F6 included).
- A `.tres` stores the path of its script (docs): moving or renaming the script outside the editor breaks every `.tres` that points at it.
- Listing a data folder with `DirAccess.get_files_at()` in an exported build can return `.tres.remap` names instead of `.tres` (commonly reported, not re-verified here): strip a trailing `.remap` before `load()`, and test the catalog in a real export, not only the editor.
- `res://` is likely read-only while the game runs (docs): runtime writes go to `user://` only.
- Untyped `get_node()` calls in `_process`: cache with `@onready`.
- GDScript tooling: `gdformat`/`gdlint` (Scony/godot-gdscript-toolkit) last tagged 4.5.0 on 2025-10-09, no push since: after a Godot upgrade, run it over the project before trusting it on new syntax (4.5 added abstract classes and variadic args; I did not test whether the toolkit parses them).

## Related
- [[godot4-patterns]] — signal/call/typing rules this note builds on
- [[godot-save-systems]] — how Resource data and run state reach disk
- [[eng-state-and-data-modeling]] — definition vs runtime state split
- [[scoping-and-mvp-triage]] — keep structure proportional to the project
- [[gl-system-and-core-design]] — engine-independent boot, state machine and services
- [[unity-architecture-patterns]] — the Unity counterpart

## Sources
- https://docs.godotengine.org/en/stable/tutorials/best_practices/project_organization.html (checked 2026-12-03)
- https://github.com/godotengine/godot-docs/tree/master/tutorials/best_practices (autoloads_versus_regular_nodes.rst, logic_preferences.rst, version_control_systems.rst; read 2026-12-03)
- https://docs.godotengine.org/en/stable/classes/class_resource.html (checked 2026-12-03)
- https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html
- https://github.com/abmarnie/godot-architecture-organization-advice (MIT, community opinion)
- https://godotengine.org/releases/4.6/ (Unique Node IDs)
- https://github.com/Scony/godot-gdscript-toolkit (release/push dates via GitHub API 2026-12-03)
