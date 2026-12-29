---
description: 'Motion numbers and rules: duration tokens by size/distance, easing per enter/exit, what to animate (and what not), stagger, reduced motion, hover/press timing, transitions, apps vs sites vs games. Read before writing any animation or transition.'
tags: [ui-ux]
updated: 2026-12-03
---
# Motion and timing

This note is the timing and rules layer. Latency budget rules: [[responsiveness-and-latency]]. What each "feel" word means for motion: [[feel-vocabulary]].

## Recommendations
- Motion is part of each product's identity and must fit what the product is. Never reuse a signature effect across sites because it was liked once (see [[ui-ux-lessons]]).
- Match motion to the site type: a calm utility app gets quick, quiet motion; things flying off the screen don't fit it. Work out which animations suit which type of site. Per-type budgets: [[websites-by-type]].
- The same effect can be right on one site and wrong on another: falling words can feel overused on a SaaS landing page or a utility app, and still fit an astronomy club page. Ask whether the motion means something for this subject.
- Default: shortest duration that is not jarring. NN/g: animations are more often too long than too short. Range 100-400 ms; past ~500 ms feels like a drag.
- Input feedback (press, toggle, hover) starts the same frame as the input. The animation may take 80-150 ms, but the first visual change must be immediate. A 100 ms limit is the "feels instant" window (RAIL, web.dev).
- Enter = ease-out (fast start, soft landing). Exit = ease-in (accelerates away) and ~20-30% shorter than enter. Never `linear` for movement (only for continuous spin, progress fill, marquee).
- Animate `transform` and `opacity` only. Everything else (width, height, top/left, box-shadow blur, filter blur) triggers layout or paint (web.dev).
- Frequent actions get less motion. NN/g: the more often users see an animation, the shorter and subtler. Command palettes, list selection, tab switches, hotkey actions: 0-100 ms or none.
- Always ship a reduced-motion path (see below). Replace big movement with a fade, do not just delete feedback.
- One easing family and 3-4 durations per product, defined as tokens in one place. Mixed random values read as sloppy.

## Duration tokens (pick by size and distance)
Bigger area or longer travel = longer. Sources: NN/g (100 / 200-300 / 400 ceiling), Material 3 token table (read in material-components-android Motion.md), Windows motion table (167/250/333).

| Token | ms | Use |
|---|---|---|
| instant | 0-50 | color/opacity swap on hover, focus ring, press-down |
| fast | 100-150 | toggles, checkboxes, tooltips, small icon swaps, press release |
| base | 200-250 | menus, dropdowns, popovers, toasts, tab underline, card hover lift |
| slow | 300-350 | modal/dialog, side panel/drawer, page-level fade or slide |
| large | 400-450 | full-screen transition, large travel across the window, hero reveal. Ceiling for UI |
| ambient | 600-1000+ | only non-blocking decoration (background drift, a one-time celebration). Never on the path to an action |

Reference scales as published:
- Material 3 durations: short 50/100/150/200, medium 250/300/350/400, long 450/500/550/600, extra-long 700-1000. The doc says duration should increase as area/traversal increases.
- Windows (Fluent) motion: 167 / 250 / 333 ms for position, scale, rotation; opacity-only fades 83 ms linear; exits 167 ms and always combined with a fade-out.
- NN/g: simple feedback ~100 ms; substantial screen changes 200-300 ms; a popup ~300 ms in, 200-250 ms out.

## Easing
| Situation | Curve | Source / note |
|---|---|---|
| Enter screen | ease-out. Material "standard decelerate" `cubic-bezier(0,0,0,1)`; Windows "direct entrance" same curve | strong deceleration, eye settles on the element |
| Exit screen | ease-in. Material "standard accelerate" `cubic-bezier(0.3,0,1,1)` | combine with fade-out (Windows) |
| Moves while staying on screen | ease-in-out. Material "standard" `cubic-bezier(0.2,0,0,1)`; Windows point-to-point `cubic-bezier(0.55,0.55,0,1)` | |
| Expressive/hero enter | Material emphasized decelerate `cubic-bezier(0.05,0.7,0.1,1)` | use sparingly, 1 per screen |
| Opacity only | linear or ease, 83-150 ms | Windows uses linear 83 ms |
| Constant rate (spinner, progress, rotation) | linear | Fluent: linear only where a steady rate is needed |
| Playful settle (switch, drawer, drag release, game UI pop) | spring or overshoot, e.g. `cubic-bezier(0.34,1.56,0.64,1)` (rule of thumb) | one small overshoot (3-8%), never bouncing repeatedly in productivity UI |
NN/g warns ease-in-out on exits can feel unresponsive because the start is slow. A default `ease` is acceptable only as a fallback.

## What to animate / what not
Animate: state changes the user caused (press, toggle, open/close), position changes so the user can follow where something went (reorder, add/remove list items), focus and selection, loading/progress, errors (a short 150-250 ms shake or color pulse).
Do not animate:
- Anything the user does 50+ times a day (autocomplete rows, list hover on dense tables, keyboard nav). Highlight instantly.
- Layout properties (see Gotchas). Use transform to fake it.
- Text content swaps that the user is reading, unless a short crossfade.
- Anything on the critical path to the next action. Do not block input during an animation: make it interruptible (a second click reverses it from the current position).
- Parallax, scroll-jacking, auto-playing loops with no pause (NN/g lists them as vestibular and seizure triggers; WCAG 2.2.2 requires pause/stop/hide for auto-starting motion).

## Stagger
- Per-item delay 30-60 ms; cap total stagger at ~300-400 ms by limiting to the first 6-8 items and revealing the rest together (rule of thumb).
- Stagger only on first reveal of a list/grid, not on every filter or re-sort.
- Order follows reading order or the action origin (menu items from the trigger outward).
- Each item still uses `base` duration; the stagger is the delay, not a longer animation.

## Hover, press, focus
| Event | Timing | Notes |
|---|---|---|
| Press (down) | 0-50 ms, scale 0.96-0.98 or darken, no delay | must show on pointer-down, not on click-up (rule of thumb) |
| Release | 100-150 ms ease-out | |
| Hover in | 100-150 ms | color, lift (translateY -1 to -2 px), shadow via opacity layer |
| Hover out | 150-200 ms, slightly slower than in | avoids flicker when the cursor grazes |
| Focus ring | 0-100 ms, appears on keyboard focus without delay | never remove outline without replacement |
| Tooltip | open delay 400-600 ms, close 0-100 ms (rule of thumb); skip the delay once one tooltip is open | |
| Toggle/switch | 150-200 ms thumb slide, ease-out | |
Touch has no hover: put hover-only information elsewhere. See [[mobile-web-patterns]].

## Page and screen transitions
- Same-level navigation (tabs, sibling pages): crossfade 150-200 ms, or no animation. Slide is for hierarchy: Windows Settings slides top-level pages up from below and sub-pages left/right, consistent in and out (Microsoft Learn motion).
- Parent to child: slide/scale from the origin element ("connected" elements keep identity: Windows connected animation, Material container transform). 250-350 ms.
- Modal: scale 0.96 to 1 plus fade, 200-300 ms in; out 150-200 ms. Scrim fades alone 150-200 ms.
- Same entry point = same motion in and out (Windows: all taskbar flyouts slide up in, down out).
- Web: keep content visible during transitions; the View Transitions API (`::view-transition`) can do crossfades and shared-element moves (not re-verified here).
- Do not delay the next screen's content to finish the previous exit. Overlap them.

## Motion by medium
| Medium | Defaults | Notes |
|---|---|---|
| Desktop apps (WPF, Tauri, Electron) | 100-250 ms, ease-out, subtle (4-8 px travel), no parallax | expect keyboard-heavy use; menus/palettes instant or <=100 ms. Use the system's reduce-animations setting (Windows: Settings > Accessibility > Visual effects > Animation effects, per MDN). WPF: animate RenderTransform/Opacity, not Width/Height |
| Websites | 200-400 ms for reveals, scroll-triggered reveal once, 12-24 px travel | scroll effects are the main abuse; keep content readable with JS off; respect `prefers-reduced-motion` |
| Games, menus | 100-250 ms, with snappy attack and more personality: overshoot, punch-scale, screen-flash | menu feedback must not slow navigation; allow skipping/instant on repeat. Sound sync: see [[game-menus-and-hud]] |
| Games, HUD | damage/pickup pops 100-200 ms; numbers tick up 300-600 ms; low-health pulse 1-1.5 s loop | info the player needs must not be hidden behind an animation; offer shake/flash off (see [[game-onboarding-and-accessibility]]) |
| Audio plugin UI | meters follow signal at frame rate with fast attack/slower release (rule of thumb); knob/slider = zero-lag direct manipulation | never animate a control the user is dragging. Defer heavy work off the paint thread |
Game feel layer (hit-stop, screen shake, squash-and-stretch) is more aggressive than app motion and is allowed there; provide an intensity option.

## Reduced motion
- CSS: `@media (prefers-reduced-motion: reduce) { ... }` placed after the normal rules, same specificity (MDN). Widely available since Jan 2020.
- Replace, do not delete: swap scale/pan/slide/parallax for a short opacity change (MDN; the Apple HIG version is unverified). Keep state-change cues (color, outline) intact.
- Vestibular triggers first: big scaling, panning, zooming, spinning, parallax, full-screen motion (MDN).
- WCAG 2.3.3 Animation from Interactions (AAA): motion caused by interaction can be disabled unless essential. WCAG 2.2.2 (A): auto-start motion over 5 s needs pause/stop/hide (5 s confirmed in the W3C Understanding 2.2.2 page).
- Fluent also asks for an in-product "no motion" setting and limiting motion to the focused element.
- Desktop/game: read the OS flag (Windows animation effects off) and also provide an in-app toggle.
- Flashing: nothing flashes more than 3 times in any one-second period, unless below the general and red flash thresholds (WCAG 2.3.1, Level A).

## Gotchas
- Scroll effects that hold a section in place while they play make the page feel stuck. Scroll should always move the page.
- Scroll snapping between sections feels the same as pinning: the page grabs control. Free scroll only.
- The 400 ms rule is for system response, not animation length: Doherty threshold says give feedback within 400 ms (Laws of UX). Spinner or skeleton after ~100-400 ms, not at 0.
- Exit longer than enter feels laggy. Reverse of that is the rule.
- Staggered long lists with `base` duration + 8 ms per item reach 1 s fast. Cap it.
- `will-change` everywhere wastes GPU memory. Add it only when profiling shows a problem and remove it after (web.dev).
- Box-shadow and blur transitions repaint every frame. Animate the opacity of a pre-rendered shadow layer instead.
- `transition: all` animates unintended properties. List them.
- Animation that replays on every filter/re-render looks broken. Trigger on real state change only.
- Infinite looping decoration steals attention from content; pause when off-screen or unfocused.
- Elastic/bounce used in a serious tool (finance, admin) reads as a toy. Fluent keeps "delight" brief and purposeful.

## Related
- [[game-feel]] — tween easing and juice for game feedback
- [[ui-and-feel]] — Roblox tween snippets
- [[math-interpolation-easing-and-smoothing]] — easing curves and springs as formulas
- [[motion-attention-and-visual-limits]] — reduced motion and vestibular limits

## Sources
- NN/g, "Executing UX Animations: Duration and Motion Characteristics": https://www.nngroup.com/articles/animation-duration/
- Material 3 motion tokens (Android docs): https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md (m3.material.io itself did not load)
- Fluent 2 motion: https://fluent2.microsoft.design/motion
- MDN prefers-reduced-motion: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion
- WCAG 2.2 Understanding 2.3.3: https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html
- WCAG 2.2 Understanding 2.3.1 and 2.2.2: https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html , https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html
- Windows motion table (167/250/333, 83 ms fade, curves): https://learn.microsoft.com/en-us/windows/apps/design/signature-experiences/motion
- web.dev animations guide: https://web.dev/articles/animations-guide ; RAIL: https://web.dev/articles/rail
- Laws of UX, Doherty Threshold: https://lawsofux.com/doherty-threshold/
- Not readable (JS-rendered): Apple HIG Motion page. Apple claims above are marked as not verified.
