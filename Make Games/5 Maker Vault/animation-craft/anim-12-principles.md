---
description: 'Disney''s 12 principles of animation in plain words, each with one game example and one UI example, plus which ones matter most for a solo dev. Read before animating anything (character, UI, VFX) or when something moves but feels dead.'
tags: [animation-craft, principles, game-feel, ui]
updated: 2026-12-03
---
# The 12 principles of animation

Origin: Ollie Johnston and Frank Thomas listed them in *The Illusion of Life* (1981) [secondary: Adobe, NYFA, university handouts]. They work for hand-drawn, 3D, sprite and UI motion. Numbers for timing are in [[anim-timing-and-easing]].

## Recommendations
- Judge by watching it run. Use these as a checklist when a movement "feels off", then fix the one principle that is missing instead of adding more effects.
- For a solo dev the highest return is five: **anticipation, ease in/out, follow-through, squash and stretch, staging/silhouette**. Do those before polishing the rest.

## How-to / examples
| # | Principle | Plain meaning | Game example | UI example |
|---|---|---|---|---|
| 1 | Squash and stretch | Things flex. Volume stays about the same: wider when squashed, thinner when stretched | Jump: stretch tall on takeoff, squash wide on landing (a few frames) | Button presses to ~0.96 scale, releases with a small pop |
| 2 | Anticipation | A small move the opposite way before the main move | Sword pulls back before the swing; player crouches before a jump | Modal dips 2-4 px or scales 0.98 before it grows in (use rarely) |
| 3 | Staging | Show one idea clearly. Test it in silhouette | Enemy attack pose reads as a black shape; the hit-box owner is obvious | One thing moves at a time; dim the rest |
| 4 | Straight ahead vs pose to pose | Two ways to work: draw frame by frame (loose, fire, smoke) or key poses then fill in (controlled, characters) | Characters: key poses first. Fire and smoke: frame by frame | Not used directly; you pick the keyframes (pose to pose) |
| 5 | Follow-through and overlapping action | Loose parts keep going after the body stops and lag behind when it starts | Cape, hair, tail, weapon trail settle after a stop | Toast overshoots then settles; list items land one after another |
| 6 | Slow in and slow out | Movement eases at the ends, fast in the middle | Walk accelerates out of the contact pose; enemy lunge starts slow | Ease-out on enter, ease-in on exit; never linear movement |
| 7 | Arcs | Natural motion follows curved paths, not straight lines | Sword swing and hand travel on an arc | Item flies to the cart on a curve, not a straight line |
| 8 | Secondary action | Small extra motion that supports the main one | Dust puff on landing, breathing while idle | Sparkle when a toggle turns on |
| 9 | Timing | Frames per action sets speed, weight and mood. Light = fast, heavy = slow [secondary] | Heavy hammer: long wind-up, short fast strike | Small things 100-200 ms, big panels 300-400 ms |
| 10 | Exaggeration | Push poses and timing past real life so they read | Attack poses bent further than a real person; hit-stop on impact | Error shake 8-12 px, not 1 px |
| 11 | Solid drawing | Believable volume, weight and balance in 3D space | 3D character weight shifts over the planted foot | Shadows and layers agree on light direction |
| 12 | Appeal | The character or element is pleasing and readable | Clear shape language, strong silhouette | Consistent shapes, spacing and motion personality |

Weight rule: heavier things take longer to start and stop; lighter things move quickly [secondary].

## Gotchas
- Anticipation too long makes controls laggy. Player-controlled actions get 1-3 frames of anticipation at most; enemies can telegraph longer so the player can react. See [[anim-character-and-sprite]].
- Exaggeration is not randomness. Keep one style (how much squash, how much overshoot) per game, like one set of tokens.
- "Straight ahead" and "pose to pose" are working methods, not looks. Do not agonise over them for UI.
- Animation is a budget item: every principle costs frames or tween code. Add the cheap ones first.

## Related
- [[anim-timing-and-easing]] — numbers and curves for principles 6 and 9
- [[anim-character-and-sprite]] — principles applied to sprite cycles and attacks
- [[anim-ui-motion]] — principles applied to interface motion
- [[anim-vfx-basics]] — secondary action and timing in effects
- [[game-feel]] — hit-stop, shake, squash recipes in Godot
- [[feel-vocabulary]] — plain words ("snappy", "floaty") mapped to moves
- [[motion-and-timing]] — UI duration tokens

## Sources
- https://www.adobe.com/creativecloud/animation/discover/principles-of-animation.html — list and origin (search snippet only, page not fully read), checked 2026-12-03
- https://people.wku.edu/joon.sung/edu/anim/3d/theory/principles.html — course notes on the 12 (snippet only), checked 2026-12-03
- Book: *The Illusion of Life* (Thomas, Johnston, 1981) — primary source, not read here
