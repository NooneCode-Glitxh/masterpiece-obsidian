---
description: 'Roblox map design: spawn rules, lobby and hub sizing, obby difficulty curve and checkpoint spacing, tycoon and sim plot layout, streaming settings and the performance numbers Roblox publishes. Read before building the map of any kit-based Roblox game.'
tags: [level-design, roblox, obby, tycoon, performance, spawn]
updated: 2026-12-03
---
# Roblox maps

## Recommendations
- Games are built from a reusable kit ([[rbx-reusable-game-kit]]). Maps are modules: one lobby, N stage or room modules, one config for the centre point and sizes.
- Test every jump and path with a thumbstick on a phone; most Roblox players are on mobile [src, per [[rbx-genre-obby]]].
- Responsiveness first: death to retry under about 1 second ([[rbx-genre-obby]]).

## How-to / examples

**Spawn design** [community unless marked]
- Spawn players facing the way they should go, back protected, not inside an active fight [Mad Studio guide].
- If everyone starts together, one open area for 12 to 20 players; later arrivals can come as timed reinforcements (30 s in one example) [DevForum tutorial].
- Spawn directly on stage 1, first obstacle in 5 to 10 s, first checkpoint under 60 s [rule, from [[rbx-genre-obby]]].
- Teleport spawns: use small marker parts per room as spawn points; a Roblox sample maps normal and corrupt rooms 6,500 studs apart and clones the corrupt room in at run time [src, Duvall Drive docs].
- Server teleports must tell anti-cheat first ([[roblox-lessons]]).

**Footprints** (about 16 players) [community, Mad Studio]: lobby 80x80 to 120x120, free-for-all 180x180 to 240x240, rule of thumb 200x200 per 16 players; go smaller if the game does not need distance. Sizes in studs; scale details in [[ld-3d-spaces-and-scale]].

**Obby difficulty and checkpoints** [community blogs, not Roblox docs]
- Ramp, do not spike. Roughly: stages 1-5 nearly everyone passes, 6-15 moderate, 16+ harder; never open with the hardest jump; add breather stages.
- Checkpoint every 3 to 5 obstacles; a checkpoint before and after a hard obstacle.
- 30 to 50 stages to start; 30 good ones beat 200 repetitive ones.
- Death costs seconds, not minutes.
- Validate the jump physics with a script ([[roblox-lessons]] found 59 impossible jumps).
- Server-validate checkpoints and finish touches; award on state change, not a debounce ([[roblox-lessons]]).

**Tycoon and sim plots** (no single official guide; derived from [[rbx-genre-tycoon]] and [[rbx-genre-simulator-collect]]):
- One identical plot per player slot, laid out round a shared central hub or around a ring, each with a gate and a visible owner sign. Same plot module, copied N times.
- Place the first dropper and the first button inside the plot entrance view so the loop is visible within 10 s of spawning [est, my rule].
- Keep the shop and upgrade area near spawn [community, lobby thread].
- Sims: zones as rings out from spawn, each tier unlocked by a gate; the next zone visible from the previous one is the pull.

**Social hub** — see [[ld-hubs-and-social-spaces]].

**Performance budgets (what Roblox publishes)** [src, Roblox docs]
- Example baseline-device budget: under 1,000 draw calls and 1,000,000 triangles; at 60 FPS a frame is 16.67 ms. Roblox gives these as one example from its own testing, not a universal limit.
- Draw distance is at least 500 studs even at lowest quality.
- Use built-in materials where possible, reuse meshes and textures, avoid partial transparency (use 0 or 1).
- Streaming: StreamingMinRadius default 64 studs, StreamingTargetRadius default 1024; keep target above min; Persistent models only rarely; Improved model streaming recommended [src, streaming docs].
- Docs give no part-count threshold. Measure with MicroProfiler ([[performance]]).
- Test on one baseline low-end device throughout; Studio's emulator is not accurate for memory [src].

## Gotchas
- Streaming makes lookups nil at join; wait for the model ([[gl-world-lessons]]).
- Streaming out loses state kept in loaded parts; keep state in data ([[gl-world-design]]).
- One huge anchored model streams in one lump; split big builds into models.
- Screenshot after every blind placement: arcade machines faced the wall, a spawn floated 1 stud ([[roblox-lessons]]).
- Do not trust forum numbers for obby stage counts; they are one blogger's rules.

## Related
- [[ld-fundamentals]] — layout basics
- [[ld-hubs-and-social-spaces]] — lobby and hangout layout
- [[rbx-genre-obby]] — loop and monetization
- [[rbx-genre-tycoon]] — dropper loop
- [[performance]] — MicroProfiler and streaming fixes
- [[rbx-round-and-lobby-system]] — lobby to map flow
- [[rbx-testing-and-tooling]] — Studio MCP tests

## Sources
- https://create.roblox.com/docs/performance-optimization/design — budgets example, checked 2026-12-03
- https://create.roblox.com/docs/workspace/streaming — radii and modes, checked 2026-12-03
- https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/main-design-requirements — room spawn pattern, checked 2026-12-03
- https://devforum.roblox.com/t/mad-studio-map-layout-design-guidebook/1246963 — sizes, spawns, checked 2026-12-03
- https://devforum.roblox.com/t/277853/1 — spawn area and reinforcements, checked 2026-12-03
- https://www.creation.dev/blog/roblox-obby-design-guide — obby curve and checkpoints, via search summary only
