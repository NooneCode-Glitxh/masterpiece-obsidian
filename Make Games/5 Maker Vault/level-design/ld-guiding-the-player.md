---
description: 'How level design points players without text: sightlines, landmarks, leading lines, light and colour, framing, breadcrumbs, affordances, signposting, the yellow paint debate, and why players get lost. Read when playtesters ask where to go or stall in a room.'
tags: [level-design, wayfinding, guidance, lighting, landmarks]
updated: 2026-12-03
---
# Guiding the player

## Recommendations
- Players give feedback in plain words ("I did not know where to go"). Treat that as a wayfinding bug, not a player flaw.
- Start with subtle cues. Add direct ones only when a playtest shows players miss the subtle ones [src, Level Design Book].
- Roblox is mostly mobile and short sessions, so the first goal must be visible without exploring.

## How-to / examples

**Players build a mental map** from paths, edges, districts, nodes and landmarks. A space without those is hard to remember [src, Level Design Book; the five-element idea is Kevin Lynch urban planning, from my memory, not re-checked]. When no landmark is visible, players estimate position from heading, speed and time, and errors pile up [src]. That is why featureless corridors lose people.

**Tools, from subtle to loud**
| Tool | How it works | Example |
|---|---|---|
| Sightline / landmark | Tall distinct object visible from afar | Half-Life 2 station exit angled at the Citadel, birds take off toward it [src] |
| Framing | Door or window frames the target | Doorway aimed at the next goal |
| Light | Lit exit in a dark space; light implies a path | Left 4 Dead (light placement implies a path) [src] |
| Colour contrast | One hue against the rest | Bright blue door in an orange landscape [src] |
| Leading lines | Floor or edge shapes point at the way | Planks off a ledge (Uncharted), train tracks (TF2) [src] |
| Breadcrumbs | Line of pickups, blood, destruction | Donkey Kong Country bananas, Doom blood [src] |
| Sound | A noise the player moves toward | Sudden explosion pulling attention [secondary] |
| Signs / UI arrow | Words or markers | In-world signs are often read as set dressing [src] |
| Objective arrow | High certainty, low immersion | BioShock arrows, GTA route [src] |

**Certainty ladder.** Low-certainty cues (a crack in a wall) can be missed; high-certainty cues (a route line) cannot. Pick the rung from the player: horror wants low, a kids' obby wants high.

**Colour code zones.** The Roblox greybox tutorial paints floors and walls by side (red, blue, orange, green) so a player knows where they are from any surface [src, Roblox docs]. Keep that as a rule even after art: each district one dominant colour.

**Affordances.** Things you can use should look usable: a handle, a lit button, a lip you can climb. Make the interactable the brightest or only-moving object in its room. Prompt ranges are in [[gl-world-design]].

**Always show something interesting.** "Players should ALWAYS be looking at something intriguing" [community, DevForum map tutorial]. A horseshoe room shows the goal but forces a detour [community].

**The yellow paint debate.** Critics call paint on ledges condescending; defenders say players cannot tell climbable from scenery without it [secondary, Wikipedia and GamesRadar]. A Witcher 4 design lead says the problem is subtlety: use the whole toolbox so each cue can be gentle [secondary]. Suggested (my pick): use paint-like cues in kit-built games and in obbies (readability beats realism), and use light and sound in horror.

## Gotchas
- Cues fight each other. Two bright things in a room split the player; one wins.
- A cue that works on a big monitor can vanish on a phone. Test on the low-end device.
- Players stray on purpose; being lost can be a goal in itself [src]. Do not "fix" it in exploration games.
- Light that guides also kills the dark mood in horror. Guide with a single warm light, not a path of lamps.
- Landmarks that move or look alike (identical rooms) cause loops of confusion.
- Reuse of identical kit rooms: add one unique landmark per room.

## Related
- [[ld-fundamentals]] — critical path and landmarks
- [[ld-horror-and-atmosphere]] — guiding without breaking fear
- [[gestalt-and-visual-hierarchy]] — what the eye sees first
- [[color-perception-and-contrast]] — contrast numbers
- [[motion-attention-and-visual-limits]] — movement pulls the eye
- [[moody-game-art]] — dark scenes that still read
- [[gl-world-lessons]] — paths into doors, floating screens

## Sources
- https://book.leveldesignbook.com/process/blockout/wayfinding.md — techniques, certainty, mental maps, checked 2026-12-03
- https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment — colour-coded greybox, checked 2026-12-03
- https://en.wikipedia.org/wiki/Yellow_paint_debate — the debate, via search summary only; page not read in full
- https://www.gamesradar.com — Witcher 4 lead on subtlety, via search summary only
- https://devforum.roblox.com/t/277853/1 — map layout tips, checked 2026-12-03
