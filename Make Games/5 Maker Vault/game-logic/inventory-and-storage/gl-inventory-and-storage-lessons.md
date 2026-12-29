---
description: 'Lessons from inventories, item trays and crates: HUD rows rebuilt under the player''s click, an item removed before its use animation played, items with no model skipped silently, equipped tools lost through paths nobody intercepted, duplicate crate drops, and item rules (no two of the same gear, small bag, no coins in crates). Read before building any inventory, hotbar, item tray, consumable or crate.'
tags: [lessons, game-logic, inventory, items, hud, crates]
updated: 2026-12-03
---
# Inventory and storage lessons

Item bugs from real games and rules for what the player carries.

## Check every time
- **Update item rows in place; never rebuild the list on every state change.** Symptom: rebuilding a consumables HUD on every health change freed the buttons under a probe that was holding one (in play, likely the button under the mouse vanishing mid-press). Fix: rows carry their stock id in metadata and are walked, not rebuilt; each row decides if it is live. Check: a probe that holds a row's button while the backing state changes and asserts the press still lands.
- **Item list syncs wait until the end of the frame, so removing an item never beats its use animation.** Symptom: the gear piece was sent away before its use played. Cause: the run state removes the item before the use signals fire, so an immediate sync hid it. Fix: coalesce syncs to end of frame; the tray hides and takes no click while a modal is open. Check: dropping the notice guard fails the probe.
- **An item with no model or handler fails loudly, never silently.** A tray that silently skips an item id with no model, or a HUD that calls `can_activate` on a host with no such method, leaves empty rows. Check: a startup assert that every item id resolves to a model and every host has the methods the HUD calls.
- **Hold an equipped item with a sweep that restores it, not by intercepting every way it can be lost.** Symptom: tools ended up back in the Backpack. Cause: a tool can be unequipped by a hotbar press, a respawn, a death or the backpack UI, too many paths to intercept. Fix: a zone sweep re-equips whenever you are in a pad without the item it owes you. Check: destroy every tool the player has; the sweep must restore it.
- **A duplicate drop still shows the item and states the refund.** Duplicates refund part of the price and the server returns the item key with the refund, so the crate spinner lands on the real item and the claim screen shows the refund. Check: a crate test with a forced duplicate.
- **Trades reset both accepts on any change.** Trade flow: request, offer a few items, both accept; any change clears both accepts; upgrades are not tradeable. Needs a two-client trade test, since solo play cannot cover it.

## Recommendations
- No duplicates: you cannot carry two of the same gear; gear count itself is unlimited.
- Small bag: start with the fewest consumables and add only what is needed.
- Special items that cost health to use and can kill need a clear cost display (see [[gl-economy-lessons]]).
- Crates: each box shows every item and its odds before Open; no coins as crate items; each item has its own icon so the mystery box is fun to look at.
- HUD: keep the bag row compact, with fewer things on screen.

## Related
- [[gl-inventory-and-storage-design]] — inventory design this note adds failures to
- [[gl-inventory-and-storage-by-engine]] — engine recipes for inventories
- [[rbx-inventory-pets-and-items]] — Roblox tools, crates and trading
- [[gl-economy-lessons]] — prices, odds and duplicate refunds
- [[ui-ux-lessons]] — HUD rows and readouts
