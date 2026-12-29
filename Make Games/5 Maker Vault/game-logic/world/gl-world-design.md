---
description: 'Engine-independent design of the world system: level structure, streaming and chunking, triggers and zones, interactables, day/night and procedural versus hand-made content, with data shapes, rules, pitfalls and a checklist. Read before laying out a level or building interactables.'
tags: [game-logic, world, design, level, streaming, triggers, interactables, day-night]
updated: 2026-12-03
---
# World system: design

Recipes: [[gl-world-by-engine]].

## Recommendations
- Roblox mass production: levels are built from a shared module library (doors, pickups, zones, a day/night cycle) with per-game layout and art. Procedural generation is reserved for games where replay is the hook.
- Responsiveness first: interactables respond to the press immediately (a prompt animates, a door starts opening) and the server confirms after.
- Server-authoritative: zone membership, door state and pickups are server facts; clients render them.
- Stability: world state that must persist (unlocked doors, placed items) saves exactly and restores to the same state ([[gl-save-and-load-design]]).

## What the system is responsible for
Holding the places the game happens in and the things that react to the player's presence or action. Sub-parts:
1. **Level structure**: hub and spoke, linear, open, or room-graph; a "critical path" plus optional branches. Greybox first, art later.
2. **Streaming and chunking**: load what is near, unload what is far, hide the seams. Chunk size is a tradeoff between load hitches and wasted memory.
3. **Triggers and zones**: volumes that fire enter, exit and stay events (safe zone, spawn zone, checkpoint, kill volume, audio reverb zone).
4. **Interactables**: doors, switches, pickups, levers, containers. One interface (`canInteract`, `interact`, `prompt`) so the player system needs no knowledge of each type.
5. **Time and environment**: day/night clock, weather, lighting presets, ambience state.
6. **Procedural vs hand-made**: hand-made gives control and pacing; procedural gives replay but needs rules, seeds and validation.

## Data shapes
```
Zone         { id, shape, tags[], onEnter, onExit }
Interactable { id, kind, state, requires[], cooldown, lockedBy }
WorldClock   { t: 0..1 of a day, dayLengthSeconds, running }
WorldSeed    { seed, generatorVersion }            // procedural: save the seed, not the map
Chunk        { id, bounds, state: unloaded|loading|active|unloading }
```
- Server holds interactable state and the clock; clients get changes by replication or events, not polling.
- Persist: the seed plus a small list of deltas (what changed from generated or authored), never the whole map ([[gl-save-and-load-design]]).
- Tag everything (`Interactable`, `SpawnPoint`, `KillZone`) so systems find objects by tag, not by path.

## Design rules
- **Readable space**: lead with light, color and silhouette ([[gestalt-and-visual-hierarchy]], [[color-perception-and-contrast]]); the player should see the next goal without a UI arrow.
- **Interaction range**: prompt at arm's reach plus a little (about 2 to 4 m for third person [rule]); show the verb and the key glyph.
- **Day/night**: a full cycle around 10 to 24 minutes for most games [rule]; drive lighting, ambience and NPC behavior from one clock value, not separate timers.
- **Streaming**: size chunks so a load fits well inside the time it takes the player to cross the margin; preload on direction, not on arrival.
- **Procedural**: validate output (reachable start to finish, no softlocks) and keep a hand-authored "set piece" layer. See [[math-noise-and-procedural-generation]].
- **Checkpoints**: place them before hard sections and after rewards; respawn rules in [[gl-player-design]].

## Gotchas
- Trigger spam: enter event fires per limb or per frame. Debounce per entity and track a set of occupants.
- Zones as the only source of truth for "is inside": a teleport skips the exit event. Recompute on teleport and on despawn.
- Stream-out destroying state: keep state in data, not in the loaded objects.
- Streamed content not yet loaded when a script looks it up (nil lookups at join).
- Day/night clock desync between clients; replicate the start time and rate, not the value each frame.
- Procedural seeds not stored, so a saved game loads a different world.
- Overlapping prompts: two interactables in range; pick the nearest or the one the camera faces.

## How it plugs into other systems
- Player: spawn points, kill volumes and interact action ([[gl-player-design]], [[gl-input-design]]).
- NPC: navmesh, spawn zones, perception blockers ([[gl-npc-design]]).
- Visual and audio: lighting presets and ambience driven by zones and time ([[gl-visual-design]], [[gl-audio-design]]).
- Inventory: pickups and containers ([[gl-inventory-and-storage-design]]); economy: shops as interactables ([[gl-economy-design]]).
- Activities: rounds reset the world to a known state ([[gl-activities-design]]).

## Checklist
- [ ] Greybox plays before art starts
- [ ] Interactables share one interface and use tags
- [ ] Zones debounced, with teleport and despawn handled
- [ ] Interactable and clock state live in data and replicate
- [ ] Chunks sized, preloaded in the direction of travel
- [ ] Procedural worlds store seed plus deltas and are validated
- [ ] One clock drives day/night effects

## Related
- [[gl-world-by-engine]] — StreamingEnabled, Area3D, Unity zones
- [[gl-visual-design]] — lighting, post-processing, LOD
- [[math-geometry-collision-and-grids]] — volumes, grids, spatial queries
- [[genre-survival-crafting]] — world and persistence in survival games
- [[genre-roguelike]] — procedural level design
- [[genre-battle-royale]] — battle royale maps as a streaming and zone case
- [[genre-cozy-farming-life-sim]] — day/night cycles that drive cozy and farming games
- [[genre-sandbox-creative]] — open worlds players build in
- [[game-and-environmental-narrative]] — levels that tell the story
- [[math-noise-and-procedural-generation]] — noise for terrain and procedural layout

## Sources
- create.roblox.com/docs/workspace/streaming (2026-12-03). Day length and range numbers are [rule], not sourced.
