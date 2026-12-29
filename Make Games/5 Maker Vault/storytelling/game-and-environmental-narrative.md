---
description: 'Telling story through play and space instead of text: environmental storytelling, Jenkins'' four narrative architectures, ludonarrative harmony, emergent stories, story as a loop reward (Hades). Read before writing item text, level dressing, an intro, a quest or lore for any game, mod or Roblox experience.'
tags: [storytelling]
updated: 2026-12-03
---
# Game and environmental narrative

In games the player completes the story by doing things. The author's job is to build space, rules and small clues that make the player's own actions read as story.

## Four ways story lives in a game (Henry Jenkins, "Game Design as Narrative Architecture", c. 2000)
| Type | Meaning | Cheap version for a solo dev |
|---|---|---|
| Evoked | Borrows a genre or story the player already knows | A tiny mood cue (neon sign, felt table) and the player fills the rest |
| Enacted | Story happens through what the player does; small "micronarratives" in moments | A single hand of cards with a scripted reaction |
| Embedded | Story is info scattered in the world, discovered by exploring | A note, a stained chair, a perk description |
| Emergent | Story arises from systems and player choices (The Sims is Jenkins's example) | Rules that produce streaks, near-misses, rivalries |
Use embedded + evoked for a first slice (cheap); add emergent only when the systems already exist.

## Environmental storytelling (Don Carson, Gamasutra, 2000; theme-park design lessons)
- Carson's guidelines, paraphrased: set up the story's rules early and do not break them; tell players where they are and who they are through the space, not a speech; show cause and effect (a broken door, a scorch mark, a fallen piano) so past events and coming danger are readable; give familiar anchors in strange places; use light and detail sparingly to steer attention.
- Practical test: cover the text. Can a stranger say what happened here from the objects alone? If not, add one cause-and-effect detail (a chair pulled out, chips left on one side).
- Moody casino: a table with one stack of chips and a glass still full tells a story with no words.
- Roblox: a hub with a half-finished mural and a locked door the NPC glances at does the job; text only on interaction ([[ui-and-feel]] in roblox).

## Text that works in a game
- **Item and perk descriptions** are the cheapest storytelling you ship: two lines, one concrete detail, one voice. Stats on line one, the story on line two. Example shape: "+10% on red. Worn smooth by someone who kept losing." Never a paragraph.
- **Barks and NPC lines**: short, reactive to the situation, in the character's voice ([[character-and-voice-building]]). Reactivity is the point.
- **Intro**: start in play; first story question within ~10 seconds of control ([[hooks-and-openings]]).
- **Tutorial text** is narrative too; keep it in the same voice, tied to the world ([[game-onboarding-and-accessibility]]).

## Story as a reward for the loop (Hades example)
- Supergiant's Greg Kasavin has described designing the story around death and restart so a failed run still moves the story and does not waste the player's time; the game watches for conditions (low health, an item, a prior meeting) and fires one of several authored events, so each player's story unfolds in a different order. (GameDeveloper write-up, checked 2026-12-03.)
- Takeaway for a run-based or hub game: write many small reactive beats, not one long script. Tag each beat with its trigger condition and a priority. See [[godot4-patterns]] for where such a dialogue queue lives in code.
- Also applies to a Discord bot: triggers are the same idea ([[persona-bot-prompting-and-cadence]]).

## Ludonarrative harmony
- Term: Clint Hocking, "Ludonarrative Dissonance in BioShock", Click Nothing blog, 7 Oct 2007. His argument (via secondary summaries; post itself not opened): the game's play pushes self-interest while its story asks for selflessness, which breaks the player's belief in the world.
- Check for your own game: list what the rules REWARD, then what the story CLAIMS to value. If they conflict, change one. A casino game that rewards greed cannot expect the player to feel the story is about restraint unless the play makes greed cost something.
- Do not overcorrect: dissonance can be the point (a game that makes you complicit). Make it deliberate and let the story notice it.

## Show don't tell, level by level
- One level = one situation + one clue. Mechanic is the verb, the world is the noun.
- Kishotenketsu pacing for levels: introduce, develop, twist, resolve ([[story-structure-essentials]]).
- Let the player discover before you explain; explain only what play could not show.
- Optional lore goes behind interaction. Critical info goes on the path.

## Mods with lore
- A mod adds items and enemies into a world that already has a story. Use evoked: reference what exists, add one new fact, and let item flavor text carry it. Do not rewrite the base game's canon.
- Release pages should lead with the premise in one line ([[mod-and-game-pages]]).

## Gotchas
- Text walls at the start are the fastest way to lose a player; move lore to objects.
- Emergent story needs readable systems: if the player cannot tell why they lost, there is no story, only noise ([[game-feel]]).
- Do not copy another game's lore. Use references for structure and mood only.
- Hocking's term is widely misused as "any gap between story and gameplay"; his original claim is narrower.

## Related
- [[story-structure-essentials]] - level and loop structure
- [[hooks-and-openings]] - opening a game
- [[character-and-voice-building]] - NPC and bark voice
- [[game-ui-by-genre]] - diegetic UI choices that carry story
- [[genre-horror]] — horror as the genre that lives on environmental story

## Sources
- Jenkins essay: https://web.mit.edu/~21fms/People/henry3/games&narrative.html (read 2026-12-03)
- Don Carson, "Environmental Storytelling", Gamasutra, 1 Mar 2000: https://www.gamedeveloper.com/design/environmental-storytelling-creating-immersive-3d-worlds-using-lessons-learned-from-the-theme-park-industry (read 2026-12-03)
- Hades narrative loop: https://gamedeveloper.com/design/how-supergiant-weaves-narrative-rewards-into-i-hades-i-cycle-of-perpetual-death (read 2026-12-03); GDC dialogue talk listing: https://gdconf.com/news/dive-dialogue-hades-gdc-2021 (not opened)
- Hocking 2007 post (secondary): https://en.wikipedia.org/wiki/Ludonarrative_dissonance (summary via search)
