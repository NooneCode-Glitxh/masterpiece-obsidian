---
description: 'Level design core: greybox first, metrics before layout, critical path, loops versus linear, pacing (beats, rest, teach-test-twist), risk and reward, teaching through layout (Mario 1-1), landmarks. Read before laying out any level, map or room for a Godot, Unity or Roblox game.'
tags: [level-design, fundamentals, greybox, pacing, layout]
updated: 2026-12-03
---
# Level design fundamentals

## Recommendations
- Judge a level by running it. The rule: walk it with the real character in the real engine before it gets art. Flying the editor camera does not count.
- Roblox games are mass-produced from a kit, so a layout must be cheap to rebuild. Greybox with plain parts, keep the numbers in one config (lobby centre as one constant, see [[roblox-lessons]]).
- Hard numbers (jump reach, door width) come from a measured table, never by eye.

## How-to / examples

**1. Metrics first.** Write down player width and height, eye height, walk and run speed, max jump height and distance, max step and slope. Everything else derives from these. Source: the Level Design Book names these metrics as the first blockout job [src].
- Hallway minimum: at least twice the player width, and it still feels a bit tight [src, book.leveldesignbook.com].
- Wall height: about 150 to 200 percent of the player figure [src].
- Door: narrower than the hall so a frame fits [src].
- Put a scale figure in the scene. Wrong scale is called the most common blockout problem [src].
- Numbers for Roblox are in [[ld-3d-spaces-and-scale]] and [[roblox-lessons]] (measured jump reach).

**2. Greybox / blockout.** Rough shapes only. Cheap to delete, so you rebuild without pain; art-passed work is expensive to change [src]. Loop: sketch, build one simple room, walk it, change it, repeat. Test massing (do shapes read), metrics (fit, jump), flow (too slow or fast), wayfinding, encounters [src]. Process and tools: [[ld-process-and-tools]].

**3. Critical path.** The route every player must take. Draw it as arrows on the plan. Then add detours around it. Multiplayer maps mark spawns and main circulation instead [src]. See [[gl-world-design]] for how zones and checkpoints sit on that path.

**4. Loops versus linear.**
| Shape | Good for | Cost |
|---|---|---|
| Linear corridor | Horror chases, scripted beats, obbies | Little choice; backtracking feels dead |
| Hub and spoke | Social games, lobbies, round starts | Hub must be readable from every spoke |
| Loop (circuit) | Multiplayer flow, chases with escape, shortcuts | Harder to guide; players lose orientation |
| Interconnected world | Soulslike style (Dark Souls: one main path plus detours and shortcuts back) | Design difficulty rises sharply with each connection [secondary] |
For a chase game a loop gives the runner an out; a dead end gives the hunter a kill spot. Choose each deliberately. Genre notes: [[genre-horror]], [[genre-soulslike]].

**5. Pacing.** A level is a list of beats (area, event, activity). Vary them: rest beats reset the player, accents stress one beat, motifs repeat [src, Level Design Book].
- Start slow and quiet. Alternate highs and lows. Prolonged intensity numbs players [src].
- Finale need not be the hardest moment [src].
- Teach, test, twist: show the idea, check the player can repeat it, then change it with less prompting [src].
- Plot an intensity graph (explore, combat, puzzle) against time. It is a judgment from playtests, not a measurement [src].

**6. Risk and reward.** Put the good thing next to the danger: a dead end with loot, a high ledge with a gap, a side room with a monster. Dead ends are the cleanest place for it, because one mistake can trap you [community, DevForum map-layout tutorial]. A path with no reward for the risky choice is just a longer path.

**7. Teach through layout (Mario 1-1).** No text. Order of events [secondary, Wikipedia and analyses]:
- First Goomba: slow, avoidable by jumping, failing costs little.
- Blocks, then a mushroom in a corridor you cannot dodge: touching things pays.
- Four pipes of different heights: hold jump longer for a higher jump.
- Pits of different widths, some with floors: safe experiments for long jumps.
Pattern: safe place to try, then a real test, then a harder remix. Use it for the first minute of every game. Platformer rules: [[genre-platformer]].

**8. Landmarks (weenies).** A tall, distinct thing visible from far away that pulls the player and gives them a reference point. Name every major area early (sniper ledge, stone arch) so playtest feedback has words [src]. More in [[ld-guiding-the-player]].

## Gotchas
- Detail before the layout plays well. Layout problems get expensive after art.
- Planning docs go stale fast; the book recommends a text outline and light docs over a big GDD [src].
- Do not cling to the plan against playtest results [src].
- A level that is only a tutorial for mechanics the player already knows is slow. Cut the teach beat for returning players.
- Impossible jumps: measure from jump physics, not eye ([[roblox-lessons]], 59 impossible jumps found once).

## Related
- [[ld-guiding-the-player]] — sightlines, light, breadcrumbs
- [[ld-3d-spaces-and-scale]] — numbers for rooms, doors, cover
- [[ld-process-and-tools]] — paper map to blockout to art
- [[gl-world-design]] — zones, triggers, streaming
- [[gl-world-lessons]] — real playtest bugs in 3D worlds
- [[game-feel]] — movement that makes the metrics matter
- [[game-and-environmental-narrative]] — story told by the space
- [[gpm-failures-and-lessons]] — what went wrong in shipped games

## Sources
- https://book.leveldesignbook.com/process/blockout — blockout purpose, steps, mistakes, checked 2026-12-03
- https://book.leveldesignbook.com/process/preproduction/pacing — beats, teach-test-twist, intensity graph, checked 2026-12-03
- https://book.leveldesignbook.com/process/layout — critical path, flow, parti, checked 2026-12-03
- https://en.wikipedia.org/wiki/World_1-1 — 1-1 teaching sequence, checked 2026-12-03
- https://devforum.roblox.com/t/277853/1 — Roblox map-layout tips, checked 2026-12-03
- Dark Souls interconnection: search results only (TheGamer, Game Developer); I did not read the full articles
