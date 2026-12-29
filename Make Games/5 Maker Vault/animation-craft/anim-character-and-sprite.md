---
description: 'Sprite and character animation for games: idle, walk, run, jump, attack cycles with typical frame counts, key poses, smears, squash, and the anticipation-action-recovery structure of attacks and hit reactions. Read before drawing or keying a character cycle.'
tags: [animation-craft, sprite, character, pixel-art, combat]
updated: 2026-12-03
---
# Character and sprite animation

Principles are in [[anim-12-principles]]; curves in [[anim-timing-and-easing]]. Making sprite sheets from renders: use the `asset-pipeline` skill. Freeze-frame and shake code: [[game-feel]].

## Recommendations
- With a small art budget (solo dev), prefer fewer, stronger frames with good key poses over many weak ones.
- Make the silhouette read first. If the pose is unreadable as a black shape, redraw it.

## How-to / examples
**Typical frame counts** (community rules of thumb, [community/est]; not from one verified source. Use as a starting range and tune by eye.)
| Cycle | Frames | Notes |
|---|---|---|
| Idle | 2-6 | Breathing: body moves 1 px. Loop slowly (150-250 ms per frame) |
| Walk | 6-8 | Key poses: contact, down, passing, up per leg. 4 is the minimum that still reads |
| Run | 6-8 (shorter per-frame time than walk) | Feet leave the ground; lean forward 1-2 px |
| Jump | 3 states: rise, apex, fall (+ land) | Often not a loop: pick the frame by vertical speed |
| Attack | 4-8 | See below |
| Hit reaction | 2-4 | Recoil pose, 1 flash frame |
| Death | 5-10 | One-way, no loop |

**Key poses first.** Draw the extremes (walk: contact, passing; attack: wind-up, strike, follow-through), check them as a 3-frame loop, then add in-betweens only where it looks jumpy.

**Attack = anticipation, action, recovery** (same idea as fighting-game startup / active / recovery frames, which are counted at 60 fps [secondary: Prima Games and Capcom frame-data guides])
- Anticipation (startup): wind-up. Player attacks: aim for roughly 3-8 frames at 60 fps for light attacks [est]; the player must feel the button did something on frame 1, so show a pose change at once.
- Action (active): the hit-box is live. Short: 2-4 frames. Draw a smear (see below).
- Recovery: return to neutral; vulnerable. Longer recovery = heavier move.
- Enemies telegraph longer (10-30 frames [est]) so the player can react. The tell must be readable: a color flash, a raised weapon silhouette, a sound.
- Hit-stop (freeze 2-8 frames, in game, not in the sprite) is counted separately from the animation. See [[game-feel]].
- Animation can be cancelled into movement early (cancel window) if the game wants responsive controls: let input interrupt recovery, not startup.

**Smears.** One frame where the weapon or limb is stretched into a blur arc, drawn instead of interpolated frames. Shows speed in 1-2 frames and keeps the pixel clean. Use on the active frames only.

**Squash and stretch in sprites.** Stretch on takeoff and fast moves, squash on landing and impacts, 1-3 frames each. Pixel games often do it in code: scale the sprite 1.2/0.8 for 2-4 frames. Cheap and works with any art.

**Hit reactions.** Order: flash white 1-2 frames, recoil pose, short knockback along the hit direction (2-6 px), return. Heavier hit = longer recoil.

**What the known games do** (only what was found)
- Dead Cells: the art lead said animations are keyframe based like 2D animation, built through a 3D to pixel render pipeline [secondary: 80.lv, via search snippet]. See [[blender-rigging-and-animation-export]] for a Blender-to-engine route.
- Firaxis's Kyle Bunk gave a GDC 2018 talk on high-resolution pixel art with fluid motion; free on the GDC YouTube channel [secondary: Game Anim page snippet]. Not watched here.
- Celeste, Hollow Knight: no animator talk with frame numbers was found. Marked not checked.
- Book: *Game Anim* by Jonathan Cooper is the standard reference for game-specific animation (responsiveness over realism) [secondary]; not read here.

## Gotchas
- Animation that looks great but delays input fails the priority stack (latency first). Cut anticipation frames before cutting responsiveness.
- Frame rate of the cycle is separate from game fps. Set a per-animation speed, not one global fps.
- Loop seams: first and last frame must not duplicate (a held frame at the seam reads as a stutter).
- Sub-pixel motion in pixel art shimmers. Snap sprite positions to whole pixels at the render scale.
- Trimmed sprite frames of different sizes jitter unless every frame keeps the same pivot.

## Related
- [[anim-12-principles]] — squash, anticipation, follow-through
- [[anim-timing-and-easing]] — frames to ms
- [[anim-vfx-basics]] — hit sparks, dust, slash effects that sit on top of these frames
- [[anim-3d-game-animation]] — the 3D route
- [[game-feel]] — hit-stop, shake, buffering
- [[toolbox-game-feel-and-juice]] — tween and shake libraries
- [[gl-visual-design]] — hit feedback design rules

## Sources
- https://primagames.com/eguides/street-fighter-v-eguide/primer/reading-frame-data — startup/active/recovery vocabulary (search snippet), checked 2026-12-03
- https://www.gameanim.com/?p=57255 — Bunk GDC 2018 pixel-animation talk pointer; no numbers on page, checked 2026-12-03
- https://80.lv/articles/case-study-dead-cells-character-art-pipeline — Dead Cells pipeline is mostly lighting; no frame counts, checked 2026-12-03
