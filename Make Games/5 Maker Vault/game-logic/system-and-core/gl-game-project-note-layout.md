---
description: 'How to use the game-logic system categories to organize design notes and code for one game project: note folder layout, matching Rojo, Godot and Unity code folders, where marketing and headline notes go, and how mass-produced Roblox games reuse kit folders. Read when starting a new game.'
tags: [game-logic, system-and-core, project-layout, roblox, godot, unity]
updated: 2026-12-03
---
# Game project note layout

One game, one note folder, one code tree, both organized by the same system names so a note and its code are findable from each other.

## Recommendations
- Same category names everywhere: notes, code and specs use the system names from this cluster (economy, activities, inventory-and-storage, save-and-load, system-and-core, player, input, npc, world, visual, audio).
- Roblox games can be mass-produced from a template: shared kit folders stay identical across games; only config and content folders differ.
- Simplicity: do not create a folder until it has a file. A Roblox obby needs no inventory folder.
- Leave each project in a state anyone can pick up cold: a project notes file plus a dated log at the root, and a spec per system that exists.

## How-to / examples
### Design-note folder for one game
Inside the game's project folder (mirrors the vault's `game-logic/` categories):
```
<game>/
  README.md                    project rules + design identity
  LOG.md                       dated outcomes
  design/
    00-overview.md             pitch, core loop, feel, scope (one page)
    economy/                   currencies.md, prices.md, event-shop.md
    activities/                quests.md, rounds.md, achievements.md
    inventory-and-storage/     items.md, trading.md
    save-and-load/             schema.md, migrations.md
    system-and-core/           boot.md, state-machine.md, config.md, events.md
    player/  input/  npc/  world/  visual/  audio/
    specs/                     one file per system, from [[gl-system-spec-template]]
  marketing/                   see below
```
Each folder starts with one file and grows; link out to the cluster notes for rules ([[gl-economy-design]], [[gl-activities-design]], [[gl-inventory-and-storage-design]], [[gl-save-and-load-design]], [[gl-system-and-core-design]]) instead of copying them.

### Matching code folders
| System | Roblox (Rojo `src/`) | Godot 4 (`res://`) | Unity 6 (`Assets/`) |
|---|---|---|---|
| economy | `server/Wallet.luau`, `server/Receipts.luau`, config in `shared/GameConfig` | `systems/economy/wallet.gd`, `data/prices.tres` | `Scripts/Economy/Wallet.cs`, `Data/PriceTable.asset` |
| activities | `server/Quests.luau`, `Rounds.server.luau` | `systems/activities/quests.gd` | `Scripts/Activities/QuestService.cs`, `Data/Quests/` |
| inventory-and-storage | `server/Inventory.luau`, `client/UiShell/Inventory` | `systems/inventory/inventory.gd`, `data/items/*.tres` | `Scripts/Inventory/`, `Data/Items/` |
| save-and-load | `server/Data.luau` | `autoload/save_service.gd` | `Scripts/Save/SaveService.cs` |
| system-and-core | `server/Main.server.luau`, `shared/Types`, `Guard`, `Log` | `autoload/` (game, events, log, config) | `Scripts/Core/`, `Scenes/Bootstrap` |
| player / input / npc / world / visual / audio | `server/Player`, `client/Input`, `server/Npc`, `Workspace` content, `client/Fx`, `client/Audio` | `systems/<name>/` | `Scripts/<Name>/` |
Rojo, Wally and testing layout: [[rbx-testing-and-tooling]]. Godot folder-at-scale and autoload rules: [[godot-project-architecture]]. Unity setup and bootstrap: [[unity-6-project-setup]], [[unity-architecture-patterns]].
- Keep data (`.tres`, ScriptableObjects, `GameConfig`) in its own folder, away from code, so balance edits never touch logic.
- Name files for the system, so a search for "economy" finds the note, the spec and the code.

### Where marketing and headline notes go
The vault's other categories hold marketing know-how; the game folder holds this game's actual copy and plans and links out:
- `marketing/headlines.md`, `marketing/store-page.md`, `marketing/thumbnails.md`, `marketing/launch-plan.md`.
- Strategy and benchmarks: [[game-metrics-that-matter]], [[steam-launch-playbook]], [[platform-comparison]], [[pricing-premium-games]] (in `game-business/`).
- Copy and content craft: [[mod-and-game-pages]], [[youtube-titles-thumbnails]], [[short-form-video]], [[devlog-and-build-in-public]], [[discord-community]] (in `promo-and-content/`).
- Roblox discovery: [[rbx-icons-thumbnails-and-titles]], [[rbx-launch-playbook]], [[rbx-discovery-algorithm]].
- Link from each system spec to the headline it supports, e.g. a rare-drop spec to the "chance to pull a golden item" headline, so features and promises stay matched.

### Mass-produced Roblox games reuse kit folders
- One template repo ([[rbx-reusable-game-kit]]) holds `src/server/Kit/*`, `src/client/UiShell`, `src/shared/Types`. These are the same in every game and change only by version bump from the kit repo.
- A new game copies the template, then fills only: `shared/GameConfig.luau` (ids, names, prices, balance), content folders (maps, models, icons), and per-game hooks (`onRoundEnd`, reward rules).
- Design notes: copy `design/` from a prior game of the same genre, delete what does not apply, and keep specs only for systems this game changes. A game that is mostly config may have 3 specs.
- Quality floor per game, even when reusing: data saves and restores, remotes validated, no unbounded loops, one playtest pass ([[rbx-game-factory-playbook]] for cadence and kill-or-keep). Genre pick for volume: [[rbx-genre-picking-for-volume]].
- Record per game in the project log: kit version, config diffs, and any hand-edit made to a kit file (there should be none).

### Worked pairings
- A round-based Roblox game: template + RoundManager, `design/activities/rounds.md`, spec `tag-conversion` (example in [[gl-system-spec-template]]), genre note [[rbx-genre-horror-asymmetric]].
- A card game: `design/economy` (chips vs meta), `design/inventory-and-storage/perks.md`; if it is ever ported, keep a parity table ([[godot-to-unity-map]]).
- A multiplayer party game: server-authoritative rules, phases as the state machine, [[small-multiplayer-netcode]] and [[genre-social-deduction-party]].

## Gotchas
- Mirroring folders by hand drifts. [rule] Keep the table above in the project README and update it when you add a system.
- A Roblox kit edited in one game stops receiving fixes; fix in the kit repo ([[rbx-reusable-game-kit]]).
- Godot `res://` paths in saves break on rename; use ids ([[gl-save-and-load-design]]).
- Unity folder moves are safe only inside the Editor (meta files).

## Related
- [[gl-system-spec-template]] — per-system spec to drop in `design/specs/`
- [[gl-system-and-core-design]] — boot, config, events the layout hangs on
- [[gl-system-and-core-by-engine]] — engine wiring of the code folders
- [[gl-economy-design]] — economy folder content
- [[gl-save-and-load-design]] — save folder content
- [[rbx-reusable-game-kit]] — shared kit folders
- [[rbx-game-factory-playbook]] — production cadence
- [[game-metrics-that-matter]] — marketing and live numbers
- [[mod-and-game-pages]] — store and page copy
