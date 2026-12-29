---
description: 'The level workflow from text outline and paper map to blockout to art pass, how to playtest a level, and the tools: Godot CSG and GridMap, Unity ProBuilder, Roblox Studio parts and snapping, TrenchBroom, plus a short level design doc template. Read when starting a new level or choosing a blockout tool.'
tags: [level-design, process, tools, godot, unity, roblox, playtest]
updated: 2026-12-03
---
# Level design process and tools

## Recommendations
- Quiet, fast loop: build, run, look, fix. Screenshot proof of the changed room before calling it done.
- Smallest tool that works. No new dependency for blockout; use what the engine ships.
- Keep docs light. One page per level, not a design bible.

## How-to / examples

**The pipeline**
1. **Concept**: 1 to 2 sentence pitch, 2 to 3 pillars, and a goal per level written as "the player should learn / feel / do ..." (not "have fun") [src, Level Design Book pre-production].
2. **Text outline first**: write what happens in the level before drawing layout [src].
3. **Paper map**: bubble diagram of rooms sized by importance, arrows for the critical path, named landmarks, door and wall plan [src, layout page]. Photo it into the project folder.
4. **Playground blockout**: a big boxy test room with varied floors, steps and jumps to tune the controller and metrics [src].
5. **Blockout**: scale figure, walls 150-200 percent of player height, halls at least twice the width; walk it with the real controller [src]. See [[ld-3d-spaces-and-scale]].
6. **Playtest and iterate**: repeat until stable.
7. **Scripting and lighting pass**, then **art pass**. Lock layout before art.

**One-page level doc** (my template, not a sourced standard)
- Goal line, pillars it serves, length target.
- Critical path (arrows), optional branches, 3 named landmarks.
- Beat list with a rest beat marked ([[ld-fundamentals]]).
- Metrics used (jump reach, door width, unit).
- Teach, test, twist list for any new mechanic.
- Playtest questions and results table.

**Playtesting a level**
- Watch, do not explain. Silent observers note where players stop, turn back or die.
- Ask: where did you think you were going; where did you feel safe; what did you skip?
- What to check: massing reads, metrics fit, flow speed, wayfinding, encounters fair, bypasses [src, Roblox greybox tutorial].
- Colour placeholder surfaces by side so testers can name where they are [src].
- Test on the baseline phone for Roblox. After each change re-check only what it touched; one full pass at the end ([[rbx-testing-and-tooling]]).
- Tools for automated reach checks: a script that validates jump gaps ([[roblox-lessons]]).

**Tools**
| Engine | Tool | Notes |
|---|---|---|
| Godot 4 | CSG nodes (CSGBox3D etc.) | Union, intersection, subtraction; for prototyping; no UVs, use triplanar materials; Bake Collision Shape under a StaticBody3D; since 4.4 Bake Mesh Instance for lightmaps and culling [src, Godot docs] |
| Godot 4 | GridMap | Place meshes on a grid from a MeshLibrary; set Cells > Size to match; collision and navmesh per item; materials must be on the mesh slot [src] |
| Unity 6 | ProBuilder | In-editor modelling, UV and vertex colour, level prototyping, play-testing, scripting API [src, docs]. Unity 6 install steps not checked |
| Unity | Also named by the book | SabreCSG, RealtimeCSG [src] |
| Roblox | Studio parts, wedges, snapping | Greybox with blocks and wedges, anchor all, snap 5 studs and 90 degrees, Test (F5), Test Here, Run (F8) [src] |
| Any | TrenchBroom | Free GPL-3.0 Quake-style brush editor with CSG, UV view, .obj export; game configs for Quake family and a Generic option [src, GitHub]. How to bring its output into Godot: not checked |
| Any | Blender | The book warns that heavy 3D art tools make gameplay tuning slow for blockout [src]; use for the art pass |

**Roblox-specific**: greybox as anchored parts with Part.Color placeholders, convert to meshes at the art pass, keep one config constant for the lobby centre so geometry follows it ([[roblox-lessons]]). Studio MCP is for tests and placement checks ([[rbx-testing-and-tooling]]).

**Godot-specific**: CSG for rooms and corridors, then bake meshes once the shape is final; GridMap for repeated modular kit pieces ([[godot4-patterns]]).

## Gotchas
- Testing by flying the editor camera hides scale and flow [src].
- Starting from a 3D art tool slows tuning [src].
- CSG left in a finished level: hide the CSG node after baking, or you get overlapping geometry [src].
- GridMap: cell size mismatch with the navigation map cell size breaks merged navmeshes [src].
- Planning docs outlive their truth. Update or delete them [src].
- Discarded rooms are research, not waste [src].

## Related
- [[ld-fundamentals]] — what the blockout is testing
- [[ld-3d-spaces-and-scale]] — numbers
- [[ld-roblox-maps]] — Roblox specifics
- [[godot4-patterns]] — Godot project patterns
- [[unity-6-project-setup]] — Unity setup
- [[rbx-testing-and-tooling]] — Roblox testing
- [[gl-world-by-engine]] — zones and streaming per engine

## Sources
- https://book.leveldesignbook.com/process/blockout — steps, tools, mistakes, checked 2026-12-03
- https://book.leveldesignbook.com/process/preproduction — pre-production, text outline, checked 2026-12-03
- https://book.leveldesignbook.com/process/layout — bubble diagrams, checked 2026-12-03
- https://docs.godotengine.org/en/stable/tutorials/3d/csg_tools.html — CSG, checked 2026-12-03
- https://docs.godotengine.org/en/stable/tutorials/3d/using_gridmaps.html — GridMap, checked 2026-12-03
- https://docs.unity3d.com/Packages/com.unity.probuilder@6.0/manual/index.html — ProBuilder, checked 2026-12-03
- https://github.com/TrenchBroom/TrenchBroom — TrenchBroom, checked 2026-12-03
- https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment — Roblox greybox, checked 2026-12-03
