---
description: 'A concrete plan for getting productive in a new tool, engine, language or craft fast: first-hour steps, build a tiny real thing, worked examples then deviate, copying and transcription, reading docs and source. Read when starting something new (a framework, JUCE, Blender, a DAW plugin, a game engine).'
tags: [learning-and-mastery]
updated: 2026-12-03
---
# Learning a new tool fast

**When Claude uses this:** The user says "I want to learn X", opens a new engine/library/DAW/software, or a task needs a tool they have not used. Also when planning a first prototype in unfamiliar tech (build the smallest slice that tests the riskiest part). Not for deep mastery of an old tool; use [[deliberate-practice-and-expertise]] for that.

## The shape of it
Novices learn faster from **studying worked solutions** than from flailing at open problems; experts learn the opposite. Sweller and Cooper (1985) found worked examples beat conventional problem solving for beginners (algebra); Kalyuga's expertise reversal work shows the benefit fades and can reverse as schemas form (via Wikipedia and search summaries; the papers were not opened). So: start by copying, move to variation, then to your own problem.

## First-hour plan
1. **Define the tiny real thing** (10 min). One sentence, finishable in a day, that you actually want: "a Fabric block that glows when powered", "a JUCE gain plugin with one knob that saves state", "a Blender low-poly prop exported to Godot". Real beats exercise because you will hit real problems.
2. **Find the shortest official path** (10 min): getting-started page, an official sample, a template repo. Run it unchanged first. Seeing it work proves your setup.
3. **Map, do not read** (10 min): skim the doc's table of contents and the project tree; name the 5-10 nouns of the tool (in Godot: scene, node, signal, resource). Write them down; this is the mental model seed ([[deliberate-practice-and-expertise]]).
4. **Copy then deviate** (20 min): type (not paste) the example, then change one thing at a time and predict the result before running. A wrong prediction is the learning.
5. **Break it on purpose** (5 min): remove a line, rename an id, pass a bad value. Reading the error message is a skill; the first error you read is the real one.
6. **Recall check** (5 min): close the docs and re-do the core step from memory ([[memory-and-retention-what-works]]).

## Copying as method
- Franklin's account in his autobiography: he took notes on essays from the Spectator, set them aside, rewrote the essays from the notes, then compared with the originals and fixed his faults. That is rebuild-and-diff: a transferable template. (The Goodreads detail about jumbling notes is secondary.)
- Kleon (*Steal Like an Artist*): copy your heroes; "steal the thinking behind the style", not the surface; credit and transform. In his framing copying is study, not plagiarism.
- Music: transcribe a part by ear (a bassline, a drum pattern, an 808 slide), rebuild the beat from a reference track, then change the key element. Same move in code (rebuild a small open-source feature from memory), UI (recreate a screen pixel by pixel from a reference for practice only, not for release), pixel art and Blender (redo a reference model).
- Rule for shipped work: never lift commercial assets or code into a shipped product; copy for study, then ship your own ([[distinctive-design]] for why identity matters).

## Reading docs and source
- Order: tutorial for the path, **reference** for exact signatures, **source or samples** when the docs are silent (mod APIs, small engines). For Fabric/Minecraft, read real mods that do the thing, not only the wiki.
- Search first by the symbol name inside the repo, then read the 30 lines around it. Do not read a codebase top to bottom.
- Version-pin: check the version of the doc matches the tool you run; old tutorials are the top cause of "it doesn't work" in modding and engines.
- Ask an AI for an explanation after you have tried; use it to review your attempt, not to replace the attempt (the generation effect: producing an answer first aids memory; Bjork lab).

## Plan by tool type (examples)
- **Engine (Godot, Unity, Roblox):** one-room slice with input, one mechanic, one win/lose; see [[godot4-patterns]], [[game-feel]].
- **Plugin or framework (JUCE, discord.js):** hello-world that persists a setting and survives restart.
- **DAW / creative software:** make a 30-second thing in a session, not a tour of menus; learn the 10 shortcuts you use in it ([[fl-studio-workflow]]).
- **Visual tool (Blender, Figma):** model or lay out one reference object end to end including export.

## Gotchas
- Tutorial hell: following guides without a project of your own. Fix: finish the tiny thing before the next video.
- Learning the tool vs learning the craft: a new tool does not need a new taste. Keep your reference library ([[taste-and-closing-the-gap]]).
- Do not learn breadth first. One vertical slice beats ten half-explored menus.
- The "learn by doing" claim has limits: pure discovery learning is weak for novices (cognitive-load findings above). Give yourself a worked example first.
- Time-box: if blocked 30 minutes, ask or search; if you then still wait, you are not learning.

## Related
- [[deliberate-practice-and-expertise]] — what to do after the first week
- [[memory-and-retention-what-works]] — keeping the tool's vocabulary
- [[taste-and-closing-the-gap]] — copywork as study of great work
- [[free-learning-paths]] — specific free courses and docs
- [[coding-resources]] — sources for programming tools
- [[godot-to-unity-map]] — learning Unity fast for the port

## Sources
- https://en.wikipedia.org/wiki/Worked-example_effect ; Kalyuga 2007, Educational Psychology Review, https://link.springer.com/article/10.1007%2Fs10648-007-9054-3 (checked 2026-12-03, via search summaries)
- Franklin, Autobiography (Spectator passage), via https://library.cscc.edu/franklin and archive.org copies (checked 2026-12-03, search summaries)
- Kleon, Steal Like an Artist, via https://en.wikipedia.com/wiki/Steal_Like_an_Artist and https://www.ted.com/podcasts/why-stealing-other-peoples-ideas-can-be-a-good-thing-transcript (checked 2026-12-03)
- Bjork lab generation effect: https://bjorklab.psych.ucla.edu/research/
