---
description: 'Item data model (stackables vs unique items), equip slots, atomic server-side trading with dupe prevention, weighted gacha rolls with one odds table; reusable InventoryKit shape. Read before building inventory, pets, loot, eggs or trading.'
tags: [roblox, systems]
updated: 2026-12-03
---
# Inventory, pets and items

## Recommendations
- Kit module `InventoryKit` (server). A game supplies a static catalog (`{[itemId]: ItemDef}`) and a config table; the kit knows nothing about what items are.
- Save ids and counts only. Names, prices, stats and models come from the catalog at runtime so rebalancing never needs a data migration.
- Two shapes: stackables `{[itemId]: count}` and unique items `{[uid]: {id, ...extra}}` (pets with levels, rolled stats, enchants). Unique items get a GUID from `HttpService:GenerateGUID(false)`.
- Equipped state stores uids or ids in named slots; the server validates ownership on every equip.
- Trades are in-memory transactions inside one server, with no yields between the final ownership check and the swap. Cross-server trading is a separate, harder feature; do not ship it by default.
- One odds table feeds both the roll and the UI. Paid random rules live in [[monetization-and-retention]].

## How-to / examples
Data shape (goes inside the profile template from [[data-and-saving]]):
```luau
--!strict
export type OwnedItem = { id: string, [string]: any }          -- extra fields per game (level, rolled stats)
export type InventoryData = {
	stacks: {[string]: number},
	items: {[string]: OwnedItem},                                 -- uid -> item
	equipped: {[string]: string},                                 -- slot -> uid or id
}
export type ItemDef = { stackable: boolean, slot: string?, maxStack: number? }
export type Config = { maxUniqueItems: number, maxEquippedPerSlot: number }
```
Kit core, add/remove/equip:
```luau
--!strict
local HttpService = game:GetService("HttpService")

local InventoryKit = {}
local CONFIG: Config = { maxUniqueItems = 500, maxEquippedPerSlot = 1 }
local catalog: {[string]: ItemDef} = {}

function InventoryKit.init(c: {[string]: ItemDef}, cfg: Config?) catalog = c; if cfg then CONFIG = cfg end end

function InventoryKit.grant(inv: InventoryData, id: string, count: number?): string?
	local def = catalog[id]
	if not def then return nil end
	if def.stackable then
		local n = (inv.stacks[id] or 0) + (count or 1)
		inv.stacks[id] = math.min(n, def.maxStack or math.huge)
		return id
	end
	local total = 0
	for _ in inv.items do total += 1 end
	if total >= CONFIG.maxUniqueItems then return nil end   -- full: caller decides what to do
	local uid = HttpService:GenerateGUID(false)
	inv.items[uid] = { id = id }
	return uid
end

function InventoryKit.take(inv: InventoryData, uidOrId: string, count: number?): boolean
	if inv.items[uidOrId] then inv.items[uidOrId] = nil; return true end
	local have = inv.stacks[uidOrId] or 0
	local n = count or 1
	if have < n then return false end
	inv.stacks[uidOrId] = if have - n > 0 then have - n else nil
	return true
end

function InventoryKit.equip(inv: InventoryData, uid: unknown, slot: unknown): boolean
	if typeof(uid) ~= "string" or typeof(slot) ~= "string" then return false end   -- remote args are untrusted
	local owned = inv.items[uid]
	local def = owned and catalog[owned.id]
	if not owned or not def or def.slot ~= slot then return false end
	inv.equipped[slot] = uid        -- single-slot version; for N slots count first against maxEquippedPerSlot
	return true
end
return InventoryKit
```
Trade as one atomic block (both players on this server, both profiles loaded here via ProfileStore session lock):
```luau
--!strict
type Offer = { uids: {string}, stacks: {[string]: number} }
-- trade session state (own module): both confirmed the SAME offer snapshot, both players present, neither mid-trade elsewhere.
local function executeTrade(a: InventoryData, offerA: Offer, b: InventoryData, offerB: Offer): boolean
	-- 1. verify everything first, no mutation
	for _, uid in offerA.uids do if not a.items[uid] then return false end end
	for _, uid in offerB.uids do if not b.items[uid] then return false end end
	for id, n in offerA.stacks do if (a.stacks[id] or 0) < n then return false end end
	for id, n in offerB.stacks do if (b.stacks[id] or 0) < n then return false end end
	-- 2. mutate with no yield between check and swap
	for _, uid in offerA.uids do b.items[uid] = a.items[uid]; a.items[uid] = nil end
	for _, uid in offerB.uids do a.items[uid] = b.items[uid]; b.items[uid] = nil end
	for id, n in offerA.stacks do a.stacks[id] -= n; b.stacks[id] = (b.stacks[id] or 0) + n end
	for id, n in offerB.stacks do b.stacks[id] -= n; a.stacks[id] = (a.stacks[id] or 0) + n end
	return true
end
```
Moving the same uid between profiles keeps unique items unique, so a crash cannot create two copies from nothing, only lose or keep one side.

Dupe-prevention checklist [rules, common sense; ProfileStore documents only session locking]:
1. Session-locked profiles (ProfileStore) so one server holds a profile at a time; it advertises this as protection against dupes in games with trading.
2. Trade lock: while a player is in a trade, block dropping, selling, equipping, and a second trade for them.
3. Confirm twice, on a snapshot: each side confirms a hash or version of the final offer; any change resets both confirmations (stops "swap the offer after accept").
4. Never yield between verify and swap (no DataStore calls, no `task.wait`, no `InvokeClient`).
5. Save both profiles right after a successful trade; if either player leaves mid-trade, cancel it and release the locks.
6. Log every trade and grant (uid, from, to, time) to an analytics custom event ([[rbx-reusable-game-kit]]) so dupes show up as anomalies.
7. Cross-server gifting: `ProfileStore:MessageAsync()` (built on MessagingService, documented for gifting where delivery matters). Treat the receiver side as an idempotent grant keyed by a message id so a retry cannot grant twice.

Weighted roll (gacha, eggs, loot) with one table:
```luau
--!strict
export type Entry = { id: string, weight: number }
local rng = Random.new()

local function roll(table_: {Entry}): string
	local total = 0
	for _, e in table_ do total += e.weight end
	local r = rng:NextNumber() * total
	for _, e in table_ do
		r -= e.weight
		if r <= 0 then return e.id end
	end
	return table_[#table_].id
end
local function percent(table_: {Entry}, id: string): number   -- the number the UI shows
	local total, w = 0, 0
	for _, e in table_ do total += e.weight; if e.id == id then w = e.weight end end
	return w / total * 100
end
```
The UI displays `percent(...)` from the same table the server rolls, so the shown odds cannot drift from the real ones. If a purchase is involved, the server rolls after `ProcessReceipt`, and the grant is part of the same receipt-handling save.

Pets: store as unique items (`{id, level, xp}`), equip cap in config. Render the following pet on the client from a replicated list of equipped pet ids per player (a folder of StringValues or attributes) to avoid server-side per-frame movement [rule].

## Gotchas
- Table keys that are GUID strings are fine in DataStore JSON; mixing array and dictionary keys in one table is not ([[networking-and-security]] remote-argument rules apply to saved data shapes too).
- Do not trust a client uid or slot string; `equip` type-checks and looks the uid up in the server's inventory.
- Stack counts must be integers; clamp and `math.floor` anything from remotes.
- Paid random items (Robux-funded) have mandatory odds disclosure and a PolicyService gate; see [[monetization-and-retention]]. Non-paid earnable rolls: still show odds, it costs nothing.
- Hitting the 4 MB value limit with large unique-item tables: keep per-item fields small and numeric, cap `maxUniqueItems`.
- Rolling on the client "for the animation" is a common exploit surface; the client plays an animation for a result the server already decided.

## Related
- [[data-and-saving]] — profile template, session lock and save timing
- [[monetization-and-retention]] — receipts and paid-random-item rules
- [[reward-schedules-and-gambling-ethics]] — design-side limits on random rewards
- [[rbx-quests-and-progression]] — quests grant items through InventoryKit
- [[rbx-reusable-game-kit]] — catalog and config stay per game, kit stays shared
- [[gl-inventory-and-storage-by-engine]] — the same inventory built in Godot and Unity
- [[eng-state-and-data-modeling]] — one source of truth for items

## Sources (checked 2026-12-03)
- https://madstudioroblox.github.io/ProfileStore/ and https://github.com/MadStudioRoblox/ProfileStore (session lock and dupe note, MessageAsync)
- https://create.roblox.com/docs/production/monetization/paid-random-items (via [[monetization-and-retention]])
- https://create.roblox.com/docs/projects/teleporting (GenerateGUID usage)
