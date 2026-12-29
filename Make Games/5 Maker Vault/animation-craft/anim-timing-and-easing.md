---
description: 'Frames versus seconds, holds, which easing curve fits which job, overshoot and anticipation starting values, spring parameters, with Material motion tokens and curves. Read when picking a duration or curve for a sprite, tween or UI animation.'
tags: [animation-craft, timing, easing, springs]
updated: 2026-12-03
---
# Timing and easing for animators

Interface duration tables and per-situation easing are already in [[motion-and-timing]]; the formulas (lerp, smoothstep, spring code) are in [[math-interpolation-easing-and-smoothing]]; Godot tween recipes in [[game-feel]]. This note is the animator's view: frames, holds, shapes of curves.

## Recommendations
- Think in frames for characters and effects, in milliseconds for UI. Convert: ms = frames x 1000 / fps. At 60 fps one frame = 16.7 ms; at 12 fps = 83 ms; at 24 fps = 41.7 ms.
- Characters animate "on twos" or "on threes" in a lot of hand-drawn work (each drawing held 2 or 3 frames) [secondary, common animation practice, not checked here]. Pixel games often run a 6-12 drawings-per-second cycle inside a 60 fps game.
- Pick one easing family per game and stick to it.

## How-to / examples
**Frame conversion table**
| Frames | at 60 fps | at 30 fps | at 12 fps |
|---|---|---|---|
| 1 | 17 ms | 33 ms | 83 ms |
| 3 | 50 ms | 100 ms | 250 ms |
| 6 | 100 ms | 200 ms | 500 ms |
| 12 | 200 ms | 400 ms | 1000 ms |

**Holds.** A hold is keeping a pose still for a few frames. Holds make impacts read: hold the strike pose 2-4 frames, plus hit-stop (see [[game-feel]]). No holds = mushy motion.

**Which curve fits**
| Curve | Shape | Use |
|---|---|---|
| Linear | constant speed | spinners, progress fills, scrolling backgrounds. Looks robotic for anything alive |
| Ease-out (quad/cubic) | fast start, soft stop | things arriving: menus, pickups, camera settling |
| Ease-in | slow start, fast end | things leaving or falling |
| Ease-in-out (sine/cubic) | slow, fast, slow | moves between two resting spots |
| Expo / quint out | very fast start, long tail | "snap into place" feel, power-ups, dash stop |
| Back out (overshoot) | passes the target then returns | pop-ins, button pops, item pickup |
| Elastic / bounce | repeated wobble | rare. Playful games only; reads cheap in tools |
Easing names above match the families listed on easings.net: sine, quad, cubic, quart, quint, expo, circ, back, each in/out/in-out [src]. That page does not print the bezier numbers; use the formulas in [[math-interpolation-easing-and-smoothing]].

**Material 3 curves and tokens** [src: material-components-android Motion.md]
- Standard `cubic-bezier(0.2, 0, 0, 1)`; standard decelerate `(0, 0, 0, 1)`; standard accelerate `(0.3, 0, 1, 1)`.
- Emphasized decelerate `(0.05, 0.7, 0.1, 1)`; emphasized accelerate `(0.3, 0, 0.8, 0.15)`. Emphasized itself is a path, not one bezier.
- Durations: 50/100/150/200 (short), 250/300/350/400 (medium), 450/500/550/600 (long), 700/800/900/1000 (extra long).

**Starting values for overshoot and anticipation** [rule of thumb unless noted; tune by eye]
- Pop overshoot: 5-10% past the target, back in 80-150 ms. CSS example: `cubic-bezier(0.34, 1.56, 0.64, 1)` (about 10% overshoot, common "easeOutBack" shape).
- Anticipation: 10-20% of the move's distance backward, 2-4 frames at 60 fps for a player action.
- Squash on landing: scale about 1.2 wide x 0.8 tall for 2-4 frames, then recover over 6-10 frames.
- Settle after overshoot: 1 to 2 swings, not 5.

**Springs** (Apple's SwiftUI and many engines describe motion with a spring instead of a duration)
- Two knobs: stiffness (how fast it pulls to target) and damping (how fast wobble dies). Damping ratio 1.0 = no overshoot (critically damped); 0.6-0.8 = small bounce; below 0.4 = wobbly.
- SwiftUI-style example from a fetch result (model recall, not the HIG text): `.spring(response: 0.3, dampingFraction: 0.8)`.
- Springs are interruptible and keep velocity when the target changes. That is their main advantage over fixed-duration tweens. Implementation: critically damped spring in [[math-interpolation-easing-and-smoothing]].

## Gotchas
- Duration-based tweens restart badly when interrupted; a spring or exp smoothing keeps velocity.
- Overshoot on layout-critical UI (sliders, text) looks like a bug.
- Frame counts depend on the game's fps and any hit-stop. State which fps your "6 frames" means.
- The Apple HIG motion page and the Material motion pages did not load as text when fetched (JS pages). Apple points below are from the model's recall, not read: purpose, brevity, respect Reduce Motion.

## Related
- [[anim-12-principles]] — timing and slow-in/slow-out as principles
- [[anim-character-and-sprite]] — frame counts for cycles
- [[anim-ui-motion]] — duration by element size
- [[motion-and-timing]] — UI duration tokens and per-situation easing
- [[math-interpolation-easing-and-smoothing]] — formulas
- [[game-feel]] — hit-stop and tween code

## Sources
- https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md — curves and duration tokens, checked 2026-12-03
- https://easings.net/ — easing family names (no numbers printed in fetch), checked 2026-12-03
- https://developer.apple.com/design/human-interface-guidelines/motion — page text did not load; not verified
- https://m3.material.io/styles/motion/easing-and-duration/tokens-specs — page text did not load; not verified
