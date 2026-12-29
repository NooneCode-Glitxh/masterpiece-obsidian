---
description: 'Engine-independent inventory and storage design: slots vs weight vs grid, stacking, item definitions vs instances, equipment, containers, storage UI, trading safety, data shapes, pitfalls and checklist. Read before designing items, backpacks, chests or loadouts.'
tags: [game-logic, inventory, items, storage]
updated: 2026-12-03
---
# Inventory and storage design (engine-independent)

## Recommendations
- Roblox games are mass-produced ("slop can be allowed... just not like crazy amounts"): one InventoryKit, per-game item tables. Floor: server owns inventory, every mutation validated, saves exact, no dupes.
- Responsiveness: opening, moving and equipping must feel instant; the UI updates optimistically and the server confirms.
- Stability: the item is data; a bad item id in a save must not corrupt the rest ([[gl-save-and-load-design]]).
- Server-authoritative multiplayer; the client sends intents ("move slot 3 to 5"), never results.

## What the system is responsible for
Knowing what the player owns, where it is, what is equipped, and enforcing capacity and rules when items move. It owns item definitions (static), item instances (per player), containers, equipment slots, and the transaction functions. Prices come from [[gl-economy-design]]; stat effects of equipment feed [[gl-player-design]].

## Sub-parts
- **Capacity model.** Pick one and say why:
  - *Slot-count* (N slots, stacks): simplest, easy UI, good for most Roblox and casual games.
  - *Weight* (carry limit): adds a decision, good for survival and loot games ([[genre-survival-crafting]]).
  - *Grid* (items occupy WxH cells): tactile puzzle, costly to build and to save. [rule] Only if the game is about inventory tension.
  - Hybrids are possible, but each extra rule is another bug source ([[eng-simplicity-and-coupling]]).
- **Stacking.** Stackable items share one entry with a `count` and a `maxStack`; unique items (rolled stats, durability) are separate instances.
- **Definition vs instance.** Definition: `id`, name, icon, stackable, maxStack, slot type, base stats, price. Instance: `defId` plus per-copy data (`count`, `uid`, `rolls`, `durability`). Never copy the definition into the instance; store `defId` and look it up ([[eng-state-and-data-modeling]]).
- **Equipment.** Named slots (weapon, head, charm). Equipped items live in the equipment map or flagged in the list, not both.
- **Containers.** Backpack, chest, stash, shop stock, loot drop: all are the same `Container` type with different rules and owners.
- **Storage UI.** Grid of slots, tooltips, drag and drop, quick-move, sort, search. Read-only mirror of server state.
- **Loadouts and hotbar.** References to inventory entries, never second copies.

## Data shapes
```
ItemDef   { id, name, kind, stackable, maxStack, equipSlot?, baseStats, price }       -- config, shared
ItemInst  { uid?, defId, count, rolls?, durability? }                                -- per player, saved
Container { id, owner, capacity, rules, entries: ItemInst[] | {slot -> ItemInst} }   -- server
Equipment { slot -> uid }                                                            -- server, saved
```
- `uid` only on non-stackables (needed for trades, logging); generate server-side.
- Saved shape holds `defId` and counts only; derived values (total weight, stat totals) are recomputed on load.
- Client mirror carries display fields; versioned so old clients ignore unknown ids safely.

## Design rules
1. **Every move is one transaction**: remove from A and add to B succeed together or neither does. Implement as "validate everything, then mutate", with no yield in the middle.
2. **Unknown def ids on load** become a placeholder or are skipped and logged, never an error that blocks login.
3. **Trading is atomic.** Both offers locked, both confirm, server swaps in one step; any change resets confirmations. Dupe prevention and gacha roll tables for Roblox: [[rbx-inventory-pets-and-items]].
4. **Cap everything**: stack sizes, slot count, entries per container, so a corrupt or exploited save cannot explode memory.
5. **Roll once, store the result.** Random stats are rolled at drop time and saved; never re-rolled on load ([[math-probability-and-expected-value]]).
6. **Drops and loot**: show the odds for paid random items ([[monetization-and-retention]]); free drops can use a weighted table with a pity counter.
7. **Sorting is a pure function** over entries; run it server-side or deterministically both sides.
8. **Selling uses the price table**; quantity sold times unit price in integers ([[gl-economy-design]]).

## Pitfalls and common bugs
- Dupes: two operations read the same state before either writes (race), or a trade that removes before the receiver is confirmed saved.
- Items stored as full copies of definitions; changing a balance number does not affect existing items.
- Grid inventories saved by pixel position instead of cell, breaking on UI change.
- Stack split and merge off-by-one, or merging stacks of different rolls.
- Equip while the item is also in a container, so it exists twice.
- UI built from the data on every change (slow with hundreds of items): update only the changed slot.
- Weight as float sum that drifts; use integer weight units.
- Items referencing deleted definitions.
- Inventory full: pickup silently destroys the item. Decide: block pickup, drop to ground, or mail it.

## How it plugs into other systems
- Pricing and shops: [[gl-economy-design]]. Activity rewards drop items: [[gl-activities-design]].
- Equipment modifies player stats: [[gl-player-design]]; use and swap actions come from [[gl-input-design]].
- World pickups and containers placed in the level: [[gl-world-design]]; NPC vendors: [[gl-npc-design]].
- Item icons and tooltips: [[gl-visual-design]]; pickup and equip sounds: [[gl-audio-design]].
- Save and load of the instance lists: [[gl-save-and-load-design]]. Item defs are config tables: [[gl-system-and-core-design]].

## Checklist
- [ ] One capacity model, written down.
- [ ] Definitions are data; instances store `defId` only.
- [ ] Every mutation is atomic and server-validated.
- [ ] Trade flow resets confirmations on any change.
- [ ] Unknown ids and overfull saves load safely.
- [ ] Caps on stack, slots and container size.
- [ ] Random rolls stored, not recomputed.
- [ ] Inventory-full behavior defined.
- [ ] UI updates per slot and feels instant.

## Related
- [[gl-inventory-and-storage-by-engine]] — Roblox, Godot 4, Unity 6 implementation
- [[gl-economy-design]] — prices, shops, trade value
- [[gl-save-and-load-design]] — item persistence and migrations
- [[gl-activities-design]] — rewards and crafting goals
- [[gl-system-and-core-design]] — config tables for definitions
- [[rbx-inventory-pets-and-items]] — Roblox item model, trading, gacha
- [[godot-project-architecture]] — Resources as item data
- [[unity-architecture-patterns]] — ScriptableObject item data
- [[eng-state-and-data-modeling]] — ids over copies, derived values
- [[genre-survival-crafting]] — weight and crafting
- [[genre-rpg-progression]] — loot and gear curves
- [[rbx-reusable-game-kit]] — shared InventoryKit

## Sources
- Roblox Balance virtual economies (EV for drop tables): https://create.roblox.com/docs/production/game-design/balance-virtual-economies
- Godot Resources: https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html
- Unity ScriptableObject: https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/scriptableobject
