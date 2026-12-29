---
description: 'How an interface animation is built: the parts of a micro-interaction, which duration fits which element size, stagger, reduced-motion handling, and the habits that make motion look cheap. Read when designing the feel of a button, panel, toast or menu, after checking motion-and-timing for exact tokens.'
tags: [animation-craft, ui, micro-interaction, accessibility]
updated: 2026-12-03
---
# UI motion: anatomy and taste

Exact duration tokens, easing per situation, hover/press numbers and page transitions are in [[motion-and-timing]]. Words like "snappy" or "premium" are in [[feel-vocabulary]]. This note is the thinking layer on top.

## Recommendations
- Order of priority: instant response first, then polish. The first visual change on input must land the same frame (see [[responsiveness-and-latency]]).
- Each product gets its own motion personality (a few durations, one easing family), never a default template.

## How-to / examples
**Anatomy of a micro-interaction** (Dan Saffer's four parts, from his book *Microinteractions* [secondary, recalled; not re-read]): trigger (user or system starts it), rules (what happens), feedback (what you see/hear), loops and modes (what happens on repeat or over time). Use it as a checklist when a control feels unfinished.

**Anatomy of one animation:** state A, state B, duration, curve, delay, what else moves with it. Write all six down for each token you define.

**Duration by element size** (Material says duration grows with area and travel [src]; numbers below from [[motion-and-timing]] and the Material tokens)
| Element | Duration |
|---|---|
| Color or opacity swap, press | 50-100 ms |
| Small control: checkbox, switch, icon swap | 100-200 ms |
| Menu, tooltip, toast, dropdown | 150-250 ms |
| Dialog, side panel | 250-350 ms |
| Full-screen change, hero | 350-450 ms |
Exit is shorter than enter, about 70-80% [rule].

**Stagger:** 30-60 ms between items, first 6-8 only, first reveal only. Details in [[motion-and-timing]].

**Connected motion.** Make an element grow out of the thing that triggered it (menu from its button, detail from its card) so the eye follows. Better than fading in at a random spot.

**Reduced motion** [src: MDN]
- `prefers-reduced-motion: reduce` is the OS setting; large scaling and panning are the main triggers for vestibular disorders. Put the reduce rule after the normal rule with equal specificity.
- Replace, do not just remove: swap a slide or zoom for a quick fade so state changes still show. Some motion such as fade can stay.
- Windows: Settings > Accessibility > Visual effects > Animation effects. Mac/iOS: Reduce Motion. Apple says respect it (recalled, HIG page did not load).
- Games: an option to cut shake, flash and bloom pulses (see [[motion-attention-and-visual-limits]] for flashing limits).

**What makes motion feel cheap**
- Same big bounce on everything.
- Linear easing on movement.
- Long durations (over ~500 ms) on frequent actions.
- Elements that fade in with no origin.
- Motion that blocks input or cannot be interrupted.
- Many things moving at once with no hierarchy (NN/g: animation is more often too long than too short [secondary]).
- Layout-shifting animation (animating width/height) causing jank.
- Out-of-sync sound: a click that lands 80 ms after the visual.
- Mismatched personality: bouncy toy motion in a serious tool.

**What makes it feel expensive:** fewer moves, consistent curve, tight timing (150-250 ms), small distances, subtle shadow or blur changes, sound matched to the frame, and finishing movement before the next one starts.

## Gotchas
- Looping idle animations on screen all day burn GPU and attention. Pause when out of view or unfocused.
- Test on a low-end machine: a 200 ms animation that drops to 15 fps feels slower than none.
- Motion library choices (CSS, GSAP, motion, Unity tweens): [[toolbox-game-feel-and-juice]].
- Effect ideas catalog: the `ui-effects-catalog` skill.

## Related
- [[motion-and-timing]] — tokens, easing table, transitions
- [[feel-vocabulary]] — plain-word lookup
- [[anim-timing-and-easing]] — curve shapes, springs
- [[anim-12-principles]] — why anticipation and follow-through help UI too
- [[responsiveness-and-latency]] — the response budget
- [[motion-attention-and-visual-limits]] — flashing, attention, vection
- [[godot-ui-and-themes]] — game UI in Godot

## Sources
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion — meaning, vestibular note, replace-not-remove example, checked 2026-12-03
- https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md — duration tokens, checked 2026-12-03
- Saffer, *Microinteractions* — four-part model, not read here
