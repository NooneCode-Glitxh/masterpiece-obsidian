---
description: 'How the eye groups and ranks things before you read them: Gestalt grouping laws, preattentive features, figure-ground, with applied checks for layouts, HUDs, logos and icons. Read before laying out any screen, HUD, logo or composition, or when something "looks messy" or "nothing stands out".'
tags: [perception]
updated: 2026-12-03
---
# Gestalt grouping and visual hierarchy

Vision groups and ranks everything automatically, before conscious reading. Layout work is mostly choosing what the eye will group and what it will notice first. Use this when a screen, HUD, logo or poster feels messy, flat, or "I can't find the thing".

## How-to / examples

### Grouping laws (what the eye assumes)
| Law | What happens | Design lever |
|---|---|---|
| Proximity | Near things belong together; NN/g notes it can outweigh color or shape cues | Spacing is the cheapest grouping tool: gap inside a group < gap between groups |
| Similarity | Shared color, shape or size = same group | Same style = same role (all primary buttons alike, all links alike) |
| Common region | Things inside one boundary group | A card, panel or background tint groups without relying on gaps |
| Closure | The mind completes gaps in outlines | Logos and icons can drop strokes; dashed rings and broken outlines still read as one shape |
| Continuity | Elements on a smooth line read as one path | Align items on a line to imply sequence; a curve leads the eye |
| Common fate | Things moving together group | Animate a group with the same easing and timing so it reads as one object |
| Figure-ground | Field splits into a forward shape and a background; small, convex, enclosed regions tend to read as figure | Make the important thing the figure: contrast, enclosure, size. Negative space logos use this deliberately |
| Prägnanz | Simplest, most regular organization wins | If a layout has two valid readings, the eye picks the simpler one; remove ambiguity |

(Grouping list and one-line definitions: Wikipedia, Gestalt psychology. Common region is a later addition to the original laws, per NN/g.)

### Preattentive features (what pops without searching)
- Features that can be detected "preattentively" (Healey, NC State): hue, orientation, length/width, size, curvature, density/contrast, closure, flicker, direction and velocity of motion, 3D depth cues, lighting direction, intersection and terminators.
- Test used in the literature: a task finished in under about 200-250 ms on a display with many elements counts as preattentive, and the time stays flat as distractors increase. If search time grows with the number of items, it is serial (slow).
- One unique feature pops: one red enemy among blue ones, one bold row among regular rows.
- A target defined by a combination of two features (red AND square among red circles and blue squares) normally does NOT pop; viewers search one by one. Healey notes some exceptions involving motion, depth, color and orientation. Practical rule: signal each important state with one channel at a time, not with a combo you hope pops.
- Pop is relative. Five things in red = nothing is red. Reserve the loudest channel for one thing per screen.

### Building hierarchy (rank the 3 levels)
1. Decide the one thing that must be seen first on the screen (primary action, health bar, the track you're editing).
2. Give it a unique value on the strongest channel available: size, contrast, or motion. Luminance difference carries shape and edges better than hue difference (Ware, standard result, not re-checked here; see [[color-perception-and-contrast]]).
3. De-emphasize everything else instead of boosting the main thing: lower contrast, smaller, lighter weight. Louder everywhere = flat.
4. Group the rest with proximity and common region so the eye sees 3-5 chunks, not 30 items.
5. Squint test: blur the screenshot or view it at 10% size. The first thing still visible should be the intended first thing.

### Applied examples
- **Desktop app / site:** settings page with 20 toggles -> group into 4-5 sections with larger gaps between sections than between rows (proximity), section label in a lighter weight (similarity). Skip boxes around every group; use a tint on one (common region) only where separation is needed.
- **Game HUD:** health, ammo, objective, minimap all competing. Put the survival-critical number in the most fixed spot, give it the only saturated color on screen at the moment it matters, and let the rest sit in low-contrast neutral. Flash or pulse (flicker/motion pops) only on the state that needs action, then stop. See [[game-menus-and-hud]], [[motion-attention-and-visual-limits]].
- **Logo / icon:** one figure, one ground. Test at 16 px and in one color. Closure lets you simplify: a letter with a gap still reads. Same optical weight across a set (similarity) is what makes an icon pack feel like one family; see [[icon-systems]], [[logo-and-brand-process]].
- **Art / key art / thumbnails:** value structure first. Convert to grayscale and make sure the focal point separates from the background by luminance, then add color. Same trick for game environments: lit path and interactables as the figure against darker ground; see [[moody-game-art]].
- **Plugin UI (JUCE):** knobs that belong to one processing stage share a common region or a gap; the signal-flow order reads left to right via continuity.

## Gotchas
- Gestalt laws describe what people perceive, they do not explain why; critics call them descriptive. Treat them as checks, not a formula.
- Proximity can override similarity: two same-colored buttons far apart look unrelated, and a Cancel pushed close to Save reads as a pair. Check what is near what, not just what matches what.
- Over-boxing: borders around every group fight each other. One grouping device per relationship.
- Pop effects stop working when everything animates or glows; motion is the strongest attention grabber and is shared by a fixed budget (see [[motion-attention-and-visual-limits]]).
- Visual weight is not only size: saturation, darkness against light ground, and isolation all add weight.
- Do not rely on color alone for the pop channel (about 8% of men have a red-green deficiency); pair with luminance, shape or position.

## Related
- [[color-perception-and-contrast]] — luminance vs hue, the strongest ranking channel
- [[motion-attention-and-visual-limits]] — motion as the top attention grabber and its costs
- [[feel-vocabulary]] — "clean", "busy", "premium" translated to these levers
- [[game-menus-and-hud]] — HUD zones and info priority
- [[icon-systems]] — consistency across an icon set
- [[gl-visual-design]] — VFX readability in games
- [[lt-spacing-systems]] — proximity as spacing numbers
- [[distinctive-design]] — hierarchy rules as concrete CSS

## Sources
- Healey, "Perception in Visualization": https://www.csc2.ncsu.edu/faculty/healey/PP/ (checked 2026-12-03)
- NN/g, Proximity principle: https://www.nngroup.com/articles/gestalt-proximity/ (checked 2026-12-03)
- Wikipedia, Gestalt psychology (secondary; laws and criticism): https://en.wikipedia.org/wiki/Gestalt_psychology (checked 2026-12-03)
- Colin Ware, Information Visualization: Perception for Design (book; not opened here, named for further reading)
