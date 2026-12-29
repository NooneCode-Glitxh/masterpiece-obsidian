---
description: 'Save and load implementation per engine: Roblox (ProfileStore, BindToClose, UpdateAsync), Godot 4 (FileAccess, JSON, ConfigFile, user://), Unity 6 (persistentDataPath, JSON, File.Replace, PlayerPrefs for settings). Read when coding persistence.'
tags: [game-logic, save-and-load, roblox, godot, unity]
updated: 2026-12-03
---
# Save and load by engine

Design rules: [[gl-save-and-load-design]]. Atomic-write theory: [[safe-persistence]].

## Recommendations
- Roblox: shared Data kit; only the profile template is per game. Floor: session-locked profile, kick on failure, save on leave and shutdown.
- Outside Roblox: temp file, flush, replace, `.bak`, `schemaVersion`, safe default on corruption.
- Never block the UI or main thread noticeably.

### Roblox
**Kit vs game.** Kit ([[rbx-reusable-game-kit]]): `Data.luau` wrapping ProfileStore, kick on failure, template reconcile, `BindToClose` handling. Per game: `GameConfig.data.template` and schema migrations.

**Key APIs.** All details, limits and the full ProfileStore flow are in [[data-and-saving]]; do not re-derive them here.
- `DataStoreService:GetDataStore`, `GetOrderedDataStore`, `GetRequestBudgetForRequestType` (verified names on the service reference page).
- `DataModel:BindToClose(function(reason: Enum.CloseReason))`: the callback may yield, which is how you hold shutdown until saves finish; skip it in Studio (docs sample checks `RunService:IsStudio()`). The docs page states no maximum shutdown time, so do not assume one. [rule] Keep shutdown saves fast and parallel.
- `Players.PlayerRemoving` to end the profile session.
- Raw DataStore: `UpdateAsync` with `pcall`, backoff and jitter, never retry invalid-request errors ([[data-and-saving]]).

```luau
--!strict
-- Migration chain on top of ProfileStore's Reconcile
local MIGRATIONS: {[number]: (any) -> ()} = {
	[1] = function(d) d.wallet = {coins = d.coins or 0}; d.coins = nil end,   -- v1 -> v2
}
local CURRENT = 2
local function migrate(data: any)
	local v = data.schemaVersion or 1
	while v < CURRENT do
		local fn = MIGRATIONS[v]; if fn then fn(data) end
		v += 1
	end
	data.schemaVersion = CURRENT
end
```
- Settings (music, sensitivity) live inside the profile ([[rbx-reusable-game-kit]]).
- Test with `ProfileStore.Mock` and Studio API access enabled; back up before schema changes ([[data-and-saving]]).

**Gotchas.** `Steal` in `StartSessionAsync` bypasses locks and can dupe items. `OnSessionEnd` also fires on session theft: no final data writes there. A Studio test can write to live data if API access is on and you use the live store name: use a separate test key or Mock. Per-key write budget is small: never save per tick.

### Godot 4
**Key classes (verified on the Saving games page).** `FileAccess.open("user://save.json", FileAccess.WRITE)`, `store_line` / `store_string`, `FileAccess.file_exists`, `JSON.stringify`, `JSON.new().parse` with `get_error_message()`; `ConfigFile` for user settings; `store_var` / `get_var` for compact binary; `get_tree().get_nodes_in_group("Persist")` as the docs' pattern for finding saveable nodes ([docs](https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html)).

The vetted atomic-write code, the Windows `DirAccess.rename` delete-then-move problem, formats table and recovery order are in [[godot-save-systems]]. Pattern for this cluster:
```gdscript
# save_service.gd (autoload)
extends Node
const VERSION := 3
var systems: Dictionary = {}     # name -> object with serialize() / restore(d)

func register(name: StringName, obj: Object) -> void: systems[name] = obj

func save_all() -> bool:
	var root := {"schemaVersion": VERSION, "savedAt": int(Time.get_unix_time_from_system()), "game": {}}
	for k in systems: root.game[k] = systems[k].serialize()
	return SaveIO.write("user://save.json", root)       # temp + backup from godot-save-systems

func load_all() -> void:
	var root := SaveIO.read("user://save.json")          # tries file, .bak, .tmp
	if root.is_empty(): return                           # fresh start, do not overwrite
	root = _migrate(root)
	for k in systems:
		if root.game.has(k): systems[k].restore(root.game[k])
```
- Quit: handle `NOTIFICATION_WM_CLOSE_REQUEST` (desktop) in the autoload and save before `get_tree().quit()` ([Node docs](https://docs.godotengine.org/en/stable/classes/class_node.html)); also save on scene change events you define.
- Casino-style roguelite: meta progress and settings in separate files; run state saved only at safe points.

**Gotchas.** JSON parses all numbers as floats; cast ints back. Vector2 and Color are not JSON types (docs example stores `pos_x`, `pos_y`). Nested persistent nodes need parent-first loading. Never load player-writable `.tres`/`.res` for saves ([[godot-save-systems]]). `OS.get_user_data_dir()` shows where `user://` is; `res://` is read-only in exports.

### Unity 6
**Key APIs (verified).** `Application.persistentDataPath`: on Windows `%userprofile%\AppData\LocalLow\<company>\<product>`; Web uses IndexedDB; iOS/Android files survive app updates; tvOS returns an empty string; the path depends on company/product (and bundle id on mobile), so do not rename them after release ([docs](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/application/persistentdatapath)). Always `Path.Combine` a full path.
- Format: `JsonUtility` (fast, no dictionaries, no polymorphism) or `System.Text.Json`/Newtonsoft if you add the package (package availability unverified here). Settings may use `PlayerPrefs` (registry on Windows) but keep game state in files.
- Atomic: `File.Replace(tmp, path, bak)` pattern from [[safe-persistence]]; background thread via `Task.Run` for big writes, applying results back on the main thread. (Unity 6 `Awaitable`: unverified detail.)
- Lifecycle: save in `OnApplicationPause(true)` (mobile) and `OnApplicationQuit`, or subscribe to `Application.quitting`.
```csharp
public sealed class SaveService {
    readonly string path = Path.Combine(Application.persistentDataPath, "save.json");
    public void Write(SaveRoot root) {
        var tmp = path + ".tmp";
        File.WriteAllText(tmp, JsonUtility.ToJson(root));
        if (File.Exists(path)) File.Replace(tmp, path, path + ".bak"); else File.Move(tmp, path);
    }
    public SaveRoot Read() {
        foreach (var p in new[]{ path, path + ".bak" }) {
            try { return JsonUtility.FromJson<SaveRoot>(File.ReadAllText(p)); } catch { /* try next */ }
        }
        return null;     // caller starts fresh without overwriting
    }
}
```
**Gotchas.** `JsonUtility.FromJson` returns defaults for missing fields instead of failing: version-check explicitly. Editor Play Mode and builds share `persistentDataPath` per product, so editor runs can touch a build's save. WebGL writes are async-flushed to IndexedDB (flush on important events). Do not use ScriptableObjects as the save store ([[unity-architecture-patterns]]); see ship notes in [[unity-build-and-ship]].

## Related
- [[gl-save-and-load-design]] — what to save, versioning, recovery policy
- [[gl-system-and-core-by-engine]] — boot order, autoload, quit handling
- [[gl-economy-by-engine]] — wallet block
- [[gl-inventory-and-storage-by-engine]] — item block
- [[godot-save-systems]] — the vetted Godot writer
- [[safe-persistence]] — temp, flush, replace
- [[data-and-saving]] — ProfileStore and limits
- [[unity-architecture-patterns]] — where services live
- [[rbx-reusable-game-kit]] — the shared Roblox data kit

## Sources
- Godot Saving games: https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html
- Godot Node (notifications): https://docs.godotengine.org/en/stable/classes/class_node.html
- Unity persistentDataPath: https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/application/persistentdatapath
- Roblox DataModel / DataStoreService: https://create.roblox.com/docs/reference/engine/classes/DataModel
