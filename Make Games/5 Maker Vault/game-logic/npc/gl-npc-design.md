---
description: 'Engine-independent design of NPC systems: state machines versus behavior trees versus utility AI, perception, pathfinding, spawning and director/pacing AI, with data shapes, pacing rules, pitfalls and a checklist. Read before designing enemies, bots or a horror director.'
tags: [game-logic, npc, design, ai, state-machine, behavior-tree, director]
updated: 2026-12-03
---
# NPC system: design

Recipes: [[gl-npc-by-engine]].

## Recommendations
- For horror, infection and chase loops, NPC design means threat pacing more than "smart" AI. Predictable, readable enemies beat clever ones.
- Server-authoritative: NPC decisions run on the server; clients only render and play audio ([[networking-and-security]]).
- Roblox is mass-produced: one shared NPC kit (state machine, perception, pathing wrapper, spawner) and per-game tuning tables. Quality floor: no NPC stuck in a wall, no NPC lag spike at spawn.
- Responsiveness first: NPC reaction must be on the screen within the same beat as the cause (a noise, a hit), even if the plan takes longer.

## What the system is responsible for
Perceive, decide, move, act, and appear at the right time. Sub-parts:
1. **Decision model**
   - **State machine (FSM)**: a few named states with transitions. Cheapest, debuggable, right for most enemies (idle, patrol, chase, attack, stunned). Gets messy past about 8 states or when many states share transitions; fix with a hierarchical FSM.
   - **Behavior tree (BT)**: a tree of selectors, sequences and conditions ticked from the root; reusable branches, good for composing complex routines; harder to debug the "why" without a tree visualizer.
   - **Utility AI**: score every candidate action with response curves and pick the best; produces natural-looking tradeoffs (heal vs attack), needs tuning tools. Good for a sim or squad AI, overkill for a zombie.
   - [rule] Start with an FSM. Move to a BT when states reuse sub-routines; to utility only when choices truly trade off.
2. **Perception**: sight cone plus distance, hearing from noise events with loudness falloff, memory (last known position, forget after N seconds). Perceived is not the same as true: let the player escape.
3. **Pathfinding and movement**: navmesh or waypoint graph, steering and avoidance, stuck detection, ledge and door handling.
4. **Spawning**: where, when, how many; out of sight; budgeted per frame; pooled.
5. **Director / pacing AI**: a system that tracks the player's stress and schedules threat. Valve's Left 4 Dead director is the reference: it cycles build up, peak and relax and spawns the horde to keep tension varied, rather than maximizing difficulty. I could not extract the exact phase timings from the paper; do not quote numbers from fan guides.

## Data shapes
```
NpcDef   { id, hp, speed, senses{sightRange,fovDeg,hearScale}, states{...}, tuning }
NpcState { id, defId, state, target, lastKnownPos, stateEnteredAt, path, health }
Director { intensity, phase: build|peak|relax, nextSpawnAt, budget }
```
- Server owns `NpcState`. Clients get position, animation state and health only.
- Defs are data (tables, resources, ScriptableObjects) so tuning never needs code edits.
- Do not save NPC runtime state unless the game requires it; save the world seed and progress instead ([[gl-save-and-load-design]]).

## Design rules
- **Telegraph**: attacks need a wind-up the player can read. Mind reaction time: roughly 200 ms visual plus the motor delay ([[time-perception-and-sync-thresholds]]); give dangerous attacks a longer tell than that.
- **Fairness**: an NPC that always knows where the player is feels like cheating. Add reaction delay, aim error and a memory limit.
- **Tension beats difficulty**: after a peak, give a quiet stretch. Constant pressure numbs players ([[genre-horror]]).
- **Budget**: only tick NPCs near a player every frame; far ones tick at 2 to 5 Hz [rule] or sleep.
- **Group behavior**: cap how many attackers engage at once (attack tokens) so crowds do not blob.

## Gotchas
- Path recompute every frame: recompute on a timer or when the target moves more than a threshold.
- NPC stuck on corners and doors: add stuck detection (no progress for N seconds, then re-path or teleport behind a safe point).
- Network ownership flicker for physics NPCs in Roblox; use server ownership.
- Spawning in view or on top of players; spawn from points validated out of sight.
- Perception raycasts through glass or foliage; define blocker layers.
- Death handled twice; leftover timers after despawn (cancel on destroy).

## How it plugs into other systems
- Player: damage goes through the player's single entry point ([[gl-player-design]]); perceives noise from footsteps ([[gl-audio-design]]).
- World: nav data, spawn zones and triggers come from the level ([[gl-world-design]]).
- Activities and rounds: waves and objectives drive spawn budgets ([[gl-activities-design]]).
- Core: AI ticking runs on the shared scheduler ([[gl-system-and-core-design]]).

## Checklist
- [ ] FSM states drawn as a diagram before coding
- [ ] Perception has range, cone, memory and a forget timer
- [ ] Attacks telegraphed longer than reaction time
- [ ] Spawn points validated out of sight and budgeted
- [ ] Far NPCs throttled; stuck detection present
- [ ] Defs are data; server owns state
- [ ] Director has quiet phases

## Related
- [[gl-npc-by-engine]] — implementation per engine
- [[rbx-npc-ai-and-pathfinding]] — Roblox AI depth
- [[genre-horror]] — pacing and dread
- [[rbx-genre-horror-asymmetric]] — asymmetric horror loop
- [[math-geometry-collision-and-grids]] — cones, rays, grids for perception and nav
- [[genre-soulslike]] — bosses that teach through death

## Sources
- gameprogrammingpatterns.com/state.html (state pattern, from memory of the chapter)
- Michael Booth, "The AI Systems of Left 4 Dead" (cdn.fastly.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf), summarized via search results; PDF text not extracted.
