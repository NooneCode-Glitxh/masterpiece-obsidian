---
description: 'Engine-independent save and load design: what to save, schema versioning and migration, atomic writes, autosave cadence, cloud vs local, corruption recovery, multiplayer ownership, with data shapes, pitfalls and a checklist. Read before writing any persistence.'
tags: [game-logic, save-and-load, persistence, versioning]
updated: 2026-12-03
---
# Save and load design (engine-independent)

## Recommendations
- Stability rule: state persists between sessions; saves and restores are fast and exact; failures leave data intact.
- Roblox games are mass-produced ("slop can be allowed... just not like crazy amounts"): the data kit (ProfileStore wrapper) is shared and never customized per game except the template. Floor: kick on load failure, never play on unsaved defaults, never overwrite a good save with a failed one.
- Responsiveness: never block the main or UI thread for a save you can do in the background; the player must not see a hitch (a small spinner at an explicit save point is fine).
- Server-authoritative multiplayer: the server owns player data, the client never writes it.

## What the system is responsible for
Turning live game state into durable data and back, safely. It owns the save schema, the version number, the migrations, the write path, the load path with validation, and recovery. It does NOT decide gameplay; every other system exposes `serialize()` and `restore(data)` and this system calls them ([[gl-system-and-core-design]]).

## Sub-parts
- **What to save.** Facts that cannot be recomputed: wallet ([[gl-economy-design]]), inventory instances ([[gl-inventory-and-storage-design]]), progress ([[gl-activities-design]]), unlocks, settings, play stats. [rule] Save data, not objects: ids, numbers, strings, arrays; rebuild nodes and instances from definitions.
- **What not to save.** Derived values (total weight, stat totals), caches, UI state that is cheap to rebuild, anything a definition already says.
- **Versioning and migration.** A `schemaVersion` integer in every save; a chain of `migrate_n_to_n+1` functions applied in order on load. Reconcile fills new fields with defaults (ProfileStore's `Reconcile` does this on Roblox).
- **Atomic writes.** Write a temp file next to the target, flush, then swap in with a backup kept; details in [[safe-persistence]].
- **Autosave cadence.** Save at meaningful events (checkpoint, purchase, level end, room exit) plus a timer, plus on quit and on pause/background. ProfileStore autosaves every 300 s by default ([[data-and-saving]]). [rule] Save immediately after anything the player would be angry to lose (a purchase, a rare drop).
- **Cloud vs local.** Local file for single-player; platform cloud (Steam Cloud) for sync; a server database for online. Cloud sync adds conflict resolution: keep last-write-wins with a timestamp, or keep both and ask. [rule] Never silently overwrite a newer save with an older one.
- **Corruption recovery.** Validate on parse (types, ranges), fall back to `.bak`, then to a parsed `.tmp`, then to a fresh default, and tell the player; log which was used.
- **Multiplayer ownership.** One writer per record at a time: session locking on Roblox, a server process elsewhere. Two servers writing one profile is the classic item-dupe bug.
- **Settings.** Separate small file or store from game state, so a bad save never resets keybinds.

## Data shapes
```
SaveRoot { schemaVersion, savedAt, game: {...systems keyed by name...}, meta: {playTime, build} }
Slot     { id, root }            -- optional multi-slot; keep a small index file for the slot picker
Settings { schemaVersion, audio, video, controls }   -- separate file/store
```
- Owner: the server on online games; the process on single-player. Client sees only what it needs.
- Keep each system's block small and self-describing; one bad block should not prevent loading the others. [rule]
- Store timestamps as UTC unix seconds integers.

## Design rules
1. **Never write the live file in place.** A crash mid-write destroys it.
2. **Never trust the file.** Parse, validate, clamp, then use ([[eng-state-and-data-modeling]]: parse at the boundary).
3. **Bump the version on every schema change** and ship the migration with it. Test every old version against the current loader. [rule]
4. **Back up before migrating.** Keep the pre-migration file once.
5. **Failure policy.** If a load fails and no backup works, do not auto-create a new save over the broken one; keep the broken file aside ([[eng-failure-and-resilience]]).
6. **One save function, called from few places**, so cadence is auditable.
7. **Roblox DataStore limits shape cadence.** Per-key write 4 MB/min, server budget grows with players, queues drop past 30 requests (limits table in [[data-and-saving]]). Do not save per change.
8. **Desktop first-run path** must be per-user writable (`user://` in Godot, `Application.persistentDataPath` in Unity).

## Pitfalls and common bugs
- Save on `PlayerRemoving` only: a server crash or `BindToClose` timeout loses data; also autosave.
- Loading defaults when the load errored, then saving them over the real data.
- `float` through JSON losing large integers (above 2^53 store ids as strings).
- Enum or id renamed, so old saves hold unknown values.
- Saving mid-animation or mid-transition so the restored state is impossible.
- Windows rename onto an existing file is not atomic in every API ([[godot-save-systems]], [[safe-persistence]]).
- Serialized object references (node paths, asset GUIDs) that break after refactors.
- Autosave hitch from serializing large state on the main thread.
- Resource files loaded from player-writable locations can carry code (Godot): use JSON for player data.

## How it plugs into other systems
- Core calls each system's `serialize` at save points and `restore` on load ([[gl-system-and-core-design]]).
- Player position/stats ([[gl-player-design]]) and world state such as opened doors ([[gl-world-design]]) are saved blocks.
- Settings include input remaps ([[gl-input-design]]) and volumes ([[gl-audio-design]]).
- Economy and inventory demand the strictest validation (caps, unknown ids).

## Checklist
- [ ] `schemaVersion` present, migration chain tested.
- [ ] Temp file, flush, replace, backup kept.
- [ ] Recovery order: file, `.bak`, `.tmp`, default (with a message).
- [ ] Load validates and clamps; never overwrites on failure.
- [ ] Autosave at events plus timer plus quit/background.
- [ ] Single-writer rule for online data.
- [ ] Settings stored separately.
- [ ] Save time measured; no visible hitch.
- [ ] Old-save fixtures kept in the repo and loaded in tests.

## Related
- [[gl-save-and-load-by-engine]] — Roblox ProfileStore, Godot FileAccess, Unity persistentDataPath
- [[gl-system-and-core-design]] — bootstrap order and who calls save
- [[gl-economy-design]] — wallet and receipt persistence
- [[gl-inventory-and-storage-design]] — item instance saves
- [[safe-persistence]] — atomic write rules on Windows
- [[data-and-saving]] — DataStore limits and ProfileStore
- [[godot-save-systems]] — Godot format and atomic details
- [[eng-state-and-data-modeling]] — schema versions, parse at the boundary
- [[eng-failure-and-resilience]] — retries, crash-only recovery
- [[rbx-reusable-game-kit]] — shared Data module

## Sources
- Godot, Saving games: https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html
- Unity, Application.persistentDataPath: https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/application/persistentdatapath
- Roblox DataModel (BindToClose): https://create.roblox.com/docs/reference/engine/classes/DataModel
