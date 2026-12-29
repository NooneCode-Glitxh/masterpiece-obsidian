---
description: 'Horror level design: tension from lost resources, build and release pacing, safe rooms, chase spaces, previewing, reveal timing, sound as a cue, darkness, spaces that cause dread, and Doors-style room structure. Read before laying out a chase map, a room loop or a horror hub for infection-tag or asymmetric-hunter games.'
tags: [level-design, horror, atmosphere, pacing, roblox]
updated: 2026-12-03
---
# Horror and atmosphere in level design

Genre basics are in [[genre-horror]]; this note is only about space and timing.

## Recommendations
- Common loops are infection, chase and asymmetric hunts. Predictable, readable threats beat clever ones ([[gl-npc-design]]).
- Lead with light and sound before heavy scripting; cheap on Roblox ([[rbx-sound-and-atmosphere]]).

## How-to / examples

**Tension is a lost resource.** It comes from losing time, space or ammo needed for a goal, and peaks after the problem is known but before it is solved [src, Game Developer]. Amnesia's water level: monster only in water, crates to hop between, a far gate lever on a timer [src].

**Build then release.** You need both; all build bores, all release removes dread [secondary]. Too slow bores, too fast numbs [secondary]. Match the Level Design Book: rest beats reset sensitivity, avoid maxing intensity every minute [src, [[ld-fundamentals]]].

**Safe rooms.** Resident Evil style rooms reset tension, and the reluctance to leave adds its own tension [secondary, Laptop Mag]. A Dead Secret designer removed safe rooms on purpose so nowhere feels sure [secondary]. Decide per game:
- Round or run based (Doors style): safe pockets are hiding spots. In Doors the wiki says Rush and Ambush do not attack in rooms with fewer than two hiding spots (modifiers can change it) [community, TV Tropes and wiki]. Rule to copy: count hiding spots per room as a design number.
- Asymmetric hunts: a spot the hunter can reach is not safe; give a cost to hiding (noise, time).

**Chase spaces** [src, Game Developer]:
- A chase is a mostly linear space with a pursuer; choices should converge so they add stress without punishing.
- Make the threat known before the chase (Amnesia, SOMA). An unknown pursuer makes a chase unreadable.
- Reward risk: barricade doors (Outlast), shut doors behind you (Amnesia).
- Add dead ends only when navigation is meant to matter.
- Preview the space safely first, then test it under pressure (SOMA) [src].

**Reveal timing.** Show enemy behaviour safely once, then use it. Time scares for high mental load or when a reward is expected [src]. Each scare mechanic once or twice per game, repeats lose power [src]. Use the player's assumptions about controls and physics as material [src].

**Sound as cue.** A constant sound can time a threat (Amnesia gate clink) [src]. Sound direction can pull players where you want them ([[ld-guiding-the-player]]).

**Darkness.** The Game Developer piece did not cover it. Practical rule from my notes, not sourced: one readable light source per room, dark edges, keep the goal silhouette visible. Look setup: [[moody-3d-look-godot]], [[unity-urp-look-and-psx]].

**Dread without enemies.** A thesis found abnormal layouts (looping corridors, disorienting transitions) build fear with no enemy at all [secondary, SMU Guildhall abstract only]. Cheap for Roblox: a looping hallway, a door that opens on the same room.

**Room-loop structure (Doors-like).** Rooms in sequence, a door at each end, hiding spots as the only choice. This is why [[rbx-genre-horror-coop]] works for mass production: kit rooms plus a room picker. Unique per room: one landmark and one hiding layout.

## Gotchas
- Safe room too safe: players camp. Add a timer, hunger or a hunter that can enter.
- Light that guides ruins mood. Guide with sound and a single warm light.
- Low ceiling plus first-person camera clip: check metrics ([[ld-3d-spaces-and-scale]]).
- Identical kit rooms make players lose track; add a unique prop each.
- Scares that rely on pathfinding fail when agent size and door width do not match ([[rbx-npc-ai-and-pathfinding]]).
- Roblox horror pacing is slower than most; Doors reviewers call it deliberately slow [secondary, one comparison review].

## Related
- [[genre-horror]] — fear design, marketing
- [[rbx-genre-horror-coop]] — room/floor loop
- [[rbx-genre-horror-asymmetric]] — hunter and survivors
- [[rbx-sound-and-atmosphere]] — Roblox mood presets
- [[ld-guiding-the-player]] — guiding in the dark
- [[game-and-environmental-narrative]] — story in the space
- [[gl-npc-design]] — threat pacing

## Sources
- https://www.gamedeveloper.com/design/creating-horror-through-level-design-tension-jump-scares-and-chase-sequences — tension, chase, previewing, checked 2026-12-03
- https://doors-game.fandom.com/wiki/Hiding — hiding spot facts, via search summary
- https://www.tvtropes.org/pmwiki/pmwiki.php/VideoGame/DoorsRoblox — Rush and Ambush rule, via search summary; verify in game
- https://scholar.smu.edu/guildhall_leveldesign_etds/34 — spatial dread thesis, abstract only
- Laptop Mag safe-room piece, via search summary only
