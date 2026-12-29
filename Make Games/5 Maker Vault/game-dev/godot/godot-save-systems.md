---
description: 'Godot 4 save systems: JSON vs ConfigFile vs binary vs Resource saves, versioned and atomic writes that actually work on Windows (DirAccess.rename deletes first), corruption recovery, and the code-execution risk of loading Resources or objects from files. Read before writing any save, settings or run-state code.'
tags: [game-dev, godot, persistence, security]
updated: 2026-12-03
---
# Godot save systems

Godot-specific layer on top of [[safe-persistence]] (temp + replace + backup, `schemaVersion`). Snippets here are my sketches, **not run** (not tested locally); run them headless before relying on them.

## Recommendations
- A good default: `FileAccess` to `user://save.json` through a temp file + rename, a `version` field, `ConfigFile` for settings, corrupt file leads to a safe default. Saves exact and fast to restore; failures leave data intact ([[safe-persistence]]).
- Save **data, not objects**: ids, numbers, strings, arrays, dictionaries. Rebuild nodes and Resources from the catalog on load.

## How-to / examples
**Which format (docs `saving_games`, Resource/FileAccess/JSON class pages).**
| Format | Use for | Notes |
|---|---|---|
| JSON (`JSON.stringify` / `JSON.new().parse`) | run/profile saves | text, diffable, safe to parse (no code). No `Vector2`/`Color`; convert by hand. Numbers all go through float, so ints above 2^53 lose precision: store big ids as strings. |
| `ConfigFile` | settings, keybinds | INI-like, sections/keys, built for user config (docs). `InputMap` changes are not auto-saved: store remaps yourself. |
| `store_var` / `get_var` | compact binary | `get_var(allow_objects=false)` default is safe; docs warn deserialized objects can contain code that runs. Never enable objects for a file a player could swap. |
| `ResourceSaver.save()` `.tres`/`.res` | editor-authored data, dev tools | **Do not load player-writable Resource files** (see security). |

`JSON.stringify(data, "\t", true, true)`: signature `(data, indent="", sort_keys=true, full_precision=false)`; `full_precision=true` keeps exact floats. `JSON.parse_string()` returns `null` on failure with no message: use `JSON.new().parse(text)` then `get_error_message()` / `get_error_line()` to log why.

**Atomic write that works on Windows.** Source check (godotengine/godot master, read 2026-12-03): on Windows `DirAccess.rename` onto an existing file **deletes the destination first, then `MoveFileW`**, so it is not atomic and there is a gap with no save file. `FileAccess.flush()` maps to `fflush` only (I found no `FlushFileBuffers` call), so it protects against a crash, not power loss. The engine has an internal "backup save" mode (temp file + `ReplaceFileW`) but it is a C++ static not exposed to GDScript, as far as I found. So build the safety from tmp + bak and recover on load:
```gdscript
class_name SaveIO

static func write(path: String, data: Dictionary) -> bool:
	var tmp := path + ".tmp"
	var bak := path + ".bak"
	var f := FileAccess.open(tmp, FileAccess.WRITE)
	if f == null:
		push_error("save open failed: %s" % error_string(FileAccess.get_open_error()))
		return false
	f.store_string(JSON.stringify(data, "\t", true, true))
	f.flush()
	f.close()
	if FileAccess.file_exists(path):
		if FileAccess.file_exists(bak):
			DirAccess.remove_absolute(bak)
		DirAccess.rename_absolute(path, bak)     # previous good save kept
	return DirAccess.rename_absolute(tmp, path) == OK

static func read(path: String) -> Dictionary:
	for p in [path, path + ".bak", path + ".tmp"]:   # newest first; tmp only if it parses
		if not FileAccess.file_exists(p):
			continue
		var j := JSON.new()
		if j.parse(FileAccess.get_file_as_string(p)) == OK and j.data is Dictionary:
			return j.data
		push_warning("save unreadable: %s" % p)
	return {}                                       # caller builds a fresh default
```
Failure windows: crash between the two renames leaves `save.bak` + `save.tmp` (both valid), and `read()` finds them. Disk full: `store_*` return `bool` in the 4.7 docs (true on success; older versions returned void, check yours); treat a false as a failed save and keep the old file. Do not call `flush()` per frame: docs say only call it when needed.

**Version + migrate.**
```gdscript
const CURRENT := 3
static func migrate(d: Dictionary) -> Dictionary:
	var v: int = int(d.get("version", 1))     # JSON numbers come back as float
	if v < 2: d["chips"] = d.get("coins", 0); d.erase("coins"); v = 2
	if v < 3: d["perks"] = []; v = 3
	d["version"] = CURRENT
	return d
```
Copy `save.json` to `save.v2.bak` before the first write after a migration; never migrate in place on a file you have not fully re-written. Unknown `version` greater than CURRENT: refuse to load and say so, do not downgrade-overwrite.

**Save frequency and threads.** Save at safe points (end of a round, on quit, on focus-out), not mid-animation. Serialize on the main thread (cheap for small dicts), write the string on a worker only if profiling shows a hitch; keep one save in flight. In a card game save at hand-end so a crash mid-hand replays the hand, not the payout.

**Seeded RNG.** Store the seed and the draw counter, not the shuffled deck, if the run must be reproducible.

**Where `user://` is.** Windows: `%APPDATA%\Godot\app_userdata\<project name>` unless `application/config/use_custom_user_dir` is set (then `%APPDATA%\<project name>`, or `custom_user_dir_name` if set). Verify with `OS.get_user_data_dir()`; put it in the debug overlay.

## Security: loading Resources or objects from files
- A `.tres`/`.res` can carry an embedded GDScript sub-resource; loading it with `load()`/`ResourceLoader` can run attacker code. Community tool `derkork/godot-safe-resource-loader` (MIT, v0.3.0, 2025-06-24) exists because savegames shared between players are exactly this risk; its own FAQ calls its blacklist approach breakable. Forum threads reach the same conclusion: keyword scanners are weak, and `str_to_var` with objects can execute code.
- Rule: saves are **JSON/ConfigFile parsed into plain data**; `ResourceLoader` only for `res://` content you shipped. No `get_var(true)`, no `str_to_var` on untrusted text, no `JSON.to_native(..., allow_objects=true)`.
- Same class of bug outside saves: a disclosed code-execution flaw (oss-security, 2026-10-26) in `.po` translation loading, affecting Godot 4.1.0 to 4.7.2 and unpatched on 4.7.2 at disclosure: a crafted `Plural-Forms` header reaches `bytes_to_var_with_objects()`. Do not load community-supplied `.po` files in a shipped game until it is fixed (my inference from the post; it lists no official workaround). Re-check the Godot changelog for a fix after 4.7.2.
- Mods/Workshop content: parse data files you define; do not `load()` foreign `.tres`/`.pck`. See [[secrets-in-code-and-leak-response]] for the key side of that risk.
- Anti-cheat is not the goal for a single-player casino; do not encrypt saves for "security" (`FileAccess.open_encrypted_with_pass` exists; the key ships in the game). Use it only to deter casual edits, and never as the only copy.

## Gotchas
- `FileAccess.WRITE` truncates; the parent dir must exist (`DirAccess.make_dir_recursive_absolute("user://saves")`). `READ_WRITE` does not truncate.
- `res://` is likely read-only while the game runs (docs); `user://` is guaranteed writable.
- Web export: `user://` is IndexedDB, gone in private browsing ([[godot-export-and-steam]]).
- `get_open_error()` is per thread and static; read it right after the failed `open`.
- Stopping the project with F8 kills the process without closing files; unflushed data is lost (docs). Test crash recovery by killing the process between the two renames.
- Autoload `Settings` must load before the first frame so audio/window options apply on boot ([[godot-audio]]).

## Related
- [[safe-persistence]] — the language-agnostic pattern and Win32 ReplaceFile failure modes
- [[godot-project-architecture]] — definition Resources vs runtime state that gets saved
- [[eng-state-and-data-modeling]] — what belongs in save state
- [[crash-reports-and-local-logs]] — log save failures where you can find them
- [[gl-save-and-load-design]] — engine-independent schema versioning and autosave rules

## Sources
- https://docs.godotengine.org/en/stable/tutorials/io/data_paths.html and .../saving_games.html (4.7 docs, checked 2026-12-03)
- https://docs.godotengine.org/en/stable/classes/class_fileaccess.html, class_json.html, class_resourcesaver.html, class_resource.html (checked 2026-12-03)
- https://github.com/godotengine/godot/blob/master/drivers/windows/dir_access_windows.cpp and file_access_windows.cpp (read 2026-12-03; master may differ from 4.7.2)
- https://github.com/derkork/godot-safe-resource-loader and https://forum.godotengine.org/t/does-this-configfile-scanner-prevent-arbitrary-code-execution/142353
- https://seclists.org/oss-sec/2026/q4/396 (translation-loading RCE, 2026-10-26)
