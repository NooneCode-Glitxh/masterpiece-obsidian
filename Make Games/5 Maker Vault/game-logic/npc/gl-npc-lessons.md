---
description: 'Lessons from NPC and dealer work: hands and fingers that looked wrong while every check passed, a runtime solver replaced by the standard authored-clip pipeline, mis-rolled finger bones, dealing too fast, statue-like dealers, talk range that forced the player to stand on top of an NPC, AI opponents that played unfair. Read before animating, rigging or tuning any NPC, dealer or AI opponent.'
tags: [lessons, game-logic, npc, animation, ai-opponents, playtest]
updated: 2026-12-03
---
# NPC lessons

Characters that looked wrong in play, and why.

## Check every time
- **Check the mesh the player sees, not bones or stand-ins.** Symptom: probes passed while hands clipped into the table, each other and the arms. Cause: probes measured bones, not the skinned mesh; a later "every clipping count 0" was against a shrunk capsule, not the visible body. Fix: a mesh audit that skins the real body mesh; a contact-sheet review is required before any dealer model goes live. Check: the mesh audit in the full verify run.
- **When a procedural fix needs round after round, stop and copy the standard pipeline.** Symptom: many rounds of a runtime "hard border" solver for dealer hands still failed motion checks and cost several times the frame time. Fix: research how shipped games do it, then copy: each action authored as its own clip, the card on a hand socket with one release point, grips mirrored in Blender, the runtime borders deleted; the dealer script shrank to about a third of its size and its per-frame cost fell by roughly a factor of six. Rule: after 3 failed rounds on one approach, research how shipped games do it before round 4.
- **Check a rig's finger bone rolls against the skin before authoring any clip.** Symptom: fingers look messed up. Cause (proven): the right-hand grip was mirrored with a formula that needs mirrored finger rolls the rigs did not have; the build script took the palm axis from a fit well off the palm, so bones were mis-rolled by tens of degrees. Fix: palm frame from the skin's face normals, bones refit to finger centrelines, clips re-authored. Check: a clip check with a palm-frame rule and a finger-in-finger gate, plus a sheet review.
- **Hands and cards move like a real person's, at a real person's pace.** Hold cards palm facing you with thumb, pointer and middle finger; do not bend a hand backwards; do not deal too fast. Part of the speed was a bug: the deal clip ran at the square of its speed. Fix: about 1.5 s per card, a wrist limit on the peek. Check: a pace check per clip against a filmed or measured human reference.
- **A dealer reacts to what happens; a still NPC reads as broken.** A statue dealer fails. Fix: a `react(kind)` on every table dealer; cards leave the hand.
- **Measure every source of motion before cutting excess screen shake.** Cause: there was no discrete shake at all; it was the stress wave, fisheye, FOV widening and hand tremor. Fix: those cut, a short real shake only on a lost hand or knockout. Check: a feel probe.
- **NPC talk starts from comfortable reach and never locks the player in place.** Symptom: talking to an NPC feels awkward because you have to stand right next to them, and dialogue should not freeze movement. Fix: an enter distance, a slightly smaller hold distance and a switch distance, dialogue reveals letter by letter and closes when the player walks well away, blip voice. Check: dialogue reach tests; the feel still needs a human check.
- **AI opponents play by the player's limits and at human speed.** A poker dealer should play from a bank, not an endless purse; a slap-game dealer must not be faster than human recognition (see [[gl-activities-lessons]]).
- **Animation that silently does nothing is a bug to look for.** Roblox: a server write to `Motor6D.C0` failed and the play function returned early, so the punch never animated while damage still landed; the fix was `Transform` after the Character render step (see [[roblox-lessons]]).

## Recommendations
- Prefer authored clips over runtime solving for hands and props.
- Slap and deal moves land on their target; slow a head snap on a hit slightly (0.05 to 0.12 s) so it reads.
- NPC talk: walk-away dialogue with a blip voice, no standing next to them.
- Keep the dealer area 3D in every version of a game, including ports.

## Related
- [[gl-npc-design]] — NPC behaviour design this note adds failures to
- [[gl-npc-by-engine]] — engine recipes for NPCs
- [[blender-rigging-and-animation-export]] — rig and clip export rules
- [[gl-activities-lessons]] — the table games the dealers run
- [[godot-lessons]] — Godot animation import traps behind several of these
- [[game-feel]] — reactions and feedback vocabulary
