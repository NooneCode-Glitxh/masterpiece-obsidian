---
description: 'Inventory implementation per engine: Roblox (server inventory module, Tool/Backpack caveats, ProfileStore data), Godot 4 (ItemDef Resource plus Inventory node, signals), Unity 6 (ScriptableObject item defs, C# inventory service). Read when coding items, equipment, chests or trades.'
tags: [game-logic, inventory, roblox, godot, unity]
updated: 2026-12-03
---
# Inventory and storage by engine

Design rules: [[gl-inventory-and-storage-design]].

## Recommendations
- Definitions are config; instances are saved data with `defId`.
- Server (or the single process) validates every move; UI is a mirror.
- Roblox: InventoryKit is shared; item table, icons, slot rules and rarity names are per game.

### Roblox
**Kit vs game.** Kit ([[rbx-reusable-game-kit]], full model in [[rbx-inventory-pets-and-items]]): `Inventory.luau` (add, remove, move, equip, trade), the client slot-grid component. Per game: `GameConfig.items`, capacity, icons, equip effects. Quality floor: server-validated transactions, saved as `{defId, count}`, trade atomic, unknown ids skipped.

**Key APIs.**
- Data: `profile.Data.inventory` via ProfileStore ([[data-and-saving]]); mutate in memory, the profile autosaves.
- Remotes: `RemoteEvent` for intents (`Move`, `Equip`), `RemoteFunction` sparingly; validate arguments with the Guard helper ([[networking-and-security]]).
- Visible gear: `Tool` in `Player.Backpack` is Roblox's built-in model (equip puts it in the character). [rule] For custom UI or large inventories, keep your own data and create the Tool only for the equipped item. (Behavior of Backpack and Tool is from memory: unverified in this session.)
- Item definitions: a ModuleScript table in ReplicatedStorage (shared, read-only) or `Attributes` on item models. `CollectionService` tags mark pickups ([[luau-patterns]]).

```luau
--!strict
local Inventory = {}
local function find(list: {any}, defId: string): number?
	for i, e in list do if e.defId == defId then return i end end
	return nil
end
function Inventory.add(data: {any}, defs: {[string]: any}, defId: string, n: number): boolean
	local def = defs[defId]; if not def or n <= 0 then return false end
	if def.stackable then
		local i = find(data, defId)
		if i then
			if data[i].count + n > def.maxStack then return false end
			data[i].count += n; return true
		end
	end
	if #data >= 40 then return false end            -- capacity from config
	table.insert(data, {defId = defId, count = n})
	return true
end
return Inventory
```
- Trades: lock, confirm, swap in one function, reset on any edit (details in [[rbx-inventory-pets-and-items]]).

**Gotchas.** Tools are destroyed with the character on death unless handled (`StarterGear`); do not let that delete saved data. Two remotes arriving in the same frame are processed in order but each may yield: do no yielding between check and mutate. Big pet or item lists: replicate only changes ([[networking-and-security]]).

### Godot 4
**Key classes.** `ItemDef` custom `Resource` (`class_name`, `@export`), `Inventory` as a `Node` or `RefCounted` with signals, `Control` slots with `_get_drag_data` / `_can_drop_data` / `_drop_data` for drag and drop (names from memory: unverified), `Array[ItemStack]` typed arrays.
```gdscript
class_name ItemDef extends Resource
@export var id: StringName
@export var display_name: String
@export var stackable := true
@export var max_stack := 99
@export var icon: Texture2D

class_name Inventory extends Node
signal slot_changed(index: int)
@export var capacity := 24
var slots: Array = []            # of {def_id: StringName, count: int} or null

func add(def: ItemDef, n: int) -> int:     # returns leftover
	for i in slots.size():
		var s = slots[i]
		if s and s.def_id == def.id and def.stackable:
			var take := mini(n, def.max_stack - s.count)
			s.count += take; n -= take; slot_changed.emit(i)
	for i in slots.size():
		if n <= 0: break
		if slots[i] == null:
			var take := mini(n, def.max_stack)
			slots[i] = {def_id = def.id, count = take}; n -= take; slot_changed.emit(i)
	return n
```
- Load defs into a dictionary by `id` at boot; save only `{def_id, count}` with the versioned atomic writer ([[godot-save-systems]]).
- Resources are cached and shared; never mutate an `ItemDef` at runtime ([[godot-project-architecture]]).
- Perks and relics in a card roguelite are `Resource` defs; the owned list is the saved part.

**Gotchas.** A Resource referenced by path breaks when you rename the file; use stable `id` strings in saves, not `res://` paths. `queue_free` of a slot node while a drag is active errors; clear drag state first. Typed `Array[Dictionary]` loses fields: use a small `RefCounted` class if the stack grows richer.

### Unity 6
**Key classes.** `ItemDef : ScriptableObject` ([docs](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/scriptableobject)), a plain `Inventory` C# class with `event Action<int> SlotChanged`, UI Toolkit or uGUI slots ([[unity-input-and-ui]]), `JsonUtility`/`System.Text.Json` for saves.
```csharp
[CreateAssetMenu] public class ItemDef : ScriptableObject {
    public string id; public bool stackable = true; public int maxStack = 99; public Sprite icon;
}
[Serializable] public struct Stack { public string defId; public int count; }   // what gets saved

public sealed class Inventory {
    readonly Stack?[] slots; readonly IReadOnlyDictionary<string,ItemDef> defs;
    public event Action<int> SlotChanged;
    public Inventory(int cap, IReadOnlyDictionary<string,ItemDef> d) { slots = new Stack?[cap]; defs = d; }
    public int Add(string id, int n) {
        var def = defs[id];
        for (int i = 0; i < slots.Length && n > 0; i++) {
            if (slots[i] is { } s && s.defId == id && def.stackable) {
                int take = Math.Min(n, def.maxStack - s.count);
                slots[i] = new Stack { defId = id, count = s.count + take }; n -= take; SlotChanged?.Invoke(i);
            }
        }
        for (int i = 0; i < slots.Length && n > 0; i++) {
            if (slots[i] == null) {
                int take = Math.Min(n, def.maxStack);
                slots[i] = new Stack { defId = id, count = take }; n -= take; SlotChanged?.Invoke(i);
            }
        }
        return n;   // leftover
    }
}
```
- Defs registry: a list asset or Addressables labels ([[unity-build-and-ship]]); save `defId` strings, not asset references or GUIDs that change on re-import.
- Do not serialize ScriptableObject instances as save data; they are definitions.
- Online: server-side inventory with client intents ([[unity-multiplayer-options]]).

**Gotchas.** A ScriptableObject that is only referenced from a scene and never saved as an asset serializes into the scene (docs). `JsonUtility` cannot serialize dictionaries; use lists of pairs. Enter Play Mode without domain reload keeps static caches: clear the registry on start.

## Related
- [[gl-inventory-and-storage-design]] — capacity models, stacking, trade rules
- [[gl-economy-by-engine]] — price lookups and wallet calls
- [[gl-save-and-load-by-engine]] — serialization and migrations
- [[gl-system-and-core-by-engine]] — loading config tables at boot
- [[gl-activities-by-engine]] — reward drops
- [[rbx-inventory-pets-and-items]] — Roblox trading and gacha
- [[godot-project-architecture]] — Resource data patterns
- [[unity-architecture-patterns]] — SO data and bootstrap
- [[rbx-reusable-game-kit]] — the shared Roblox kit this module lives in

## Sources
- Godot Resources: https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html
- Unity ScriptableObject: https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/scriptableobject
- Roblox DataStoreService reference: https://create.roblox.com/docs/reference/engine/classes/DataStoreService
