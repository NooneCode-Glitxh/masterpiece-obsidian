---
description: 'Lookup from plain words ("snappy", "premium", "cozy", "hacker", "cheap-looking", "pop", "alive"...) to concrete design moves: type, color, spacing, shape, motion, sound, and what not to do. Read when someone says "make it feel X".'
tags: [ui-ux]
updated: 2026-12-03
---
# Feel vocabulary

Translate the word into changes, then do 2-3 of them and show a screenshot. Most entries are (rule of thumb) from common design practice; hard numbers are marked with a source. Pair with [[style-catalog]] (named looks), [[motion-and-timing]] (numbers), [[responsiveness-and-latency]] (what "snappy" really needs).

## Recommendations
- A feel word usually means 2-3 levers, not all of them. Change the levers that fit the product, keep the rest.
- "Feel" in an app is mostly latency and motion; in a site mostly type, space and color; in a game mostly motion, sound and juice.
- When two words conflict (premium + playful), pick which one wins and say it; do not blend into mush.
- Keep every change inside the product's own tokens and identity. No default template look.
- Always check contrast after a color change: WCAG 4.5:1 normal text, 3:1 large text (18 pt / 14 pt bold) and UI components.

## Lookup (type, color, space, shape, motion, sound, avoid, examples)

### Snappy / fast
- Latency: input feedback in the same frame; whole response under 100 ms feels instant (RAIL, web.dev). Pointer-down state, not click-up.
- Motion: 80-150 ms, ease-out, no entrance delays, interruptible. Skip animation on frequent actions.
- Space/shape: tight rows, small travel, no large blurs or shadows to repaint.
- Sound: very short click (under ~50 ms), same pitch family.
- Avoid: spinners for <300 ms work, fade-ins on every element, loading screens between tabs.
- Examples: Raycast (hotkey summon, keyboard-only), Linear (instant list nav). See [[software-by-type]].

### Smooth
- Motion: consistent easing everywhere, 200-300 ms for larger changes, 60 fps with only transform/opacity animating, no jumps (layout shifts).
- Detail: continuous state (scroll position, selection) preserved across transitions; connected elements keep identity (Windows "connected" principle).
- Avoid: stutter from blur/shadow animation, mixed durations, content popping in late.
- Distinguish: "smooth" and "snappy" can pull apart; smooth = no jank, snappy = no delay.

### Premium / expensive
- Type: one confident family, large size contrast, tight tracking on headings, generous line-height on body; or a refined serif with a sans.
- Color: restrained, 1 accent, deep neutrals, a metal/gold only as a rare highlight; no pure saturated defaults.
- Space: more whitespace, fewer elements, consistent 8 px grid, aligned optical edges.
- Shape: consistent radius; thin 1 px borders at low opacity; subtle layered shadows.
- Motion: slow-ish (250-400 ms), long ease-out, no bounce.
- Sound: soft, low, short; no beeps.
- Avoid: gradients on everything, stock icons, mixed icon sets, drop shadows with high opacity, more than 2 fonts.
- Examples: Apple product pages (space + type scale), Linear (restraint).
- Note: attractive design is perceived as more usable (aesthetic-usability effect, NN/g), but it hides only small problems.

### Clean / minimal
- Type: one family, 2-3 sizes in use, regular + one bold weight.
- Color: neutral base plus one accent; color means state only.
- Space: large margins, one primary action per view, hide secondary actions in menus; group by proximity instead of boxes.
- Shape: few borders; remove containers before adding them.
- Avoid: removing signifiers so buttons no longer look clickable (NN/g flat design finding); hiding critical controls; tiny gray text under 4.5:1.
- Minimal is subtraction after structure is right, not empty space with the same mess.

### Cozy / warm
- Color: warm off-white or deep warm dark (brown/plum), muted terracotta/sage/mustard, never pure #000/#fff.
- Type: rounded or humanist sans, or soft serif; larger body (16-18 px), generous line-height 1.5-1.7.
- Shape: radius 12-24 px, soft shadows, hand-drawn or paper texture accents.
- Motion: slow, gentle ease (300-500 ms), small bobs; no snaps.
- Sound: soft wood/paper/pluck, low volume, no sharp transients.
- Avoid: neon, hard edges, tight density, harsh pure-white backgrounds.
- Examples: Animal Crossing UI (rounded, bouncy, soft sounds), Stardew Valley menus (rule of thumb).

### Playful / fun
- Type: rounded or quirky display for headings, plain body.
- Color: saturated, 3-5 hues, high chroma; strong accent against a calm base.
- Shape: big radius or irregular blobs, stickers, tilts of 1-4 degrees.
- Motion: overshoot springs (3-8%), squash-and-stretch on press, 150-300 ms; confetti on success.
- Sound: pops, plinks, rising pitches on success; varied pitch to avoid repetition.
- Avoid: bouncing in error or money flows, long animations on repeated actions, tilted body text.
- Examples: Duolingo (reward feedback), Gumroad (neo-brutalist playfulness per NN/g).

### Bold / loud
- Type: very large heavy headings (extended or condensed), uppercase short labels, big numerals.
- Color: 2-3 high-contrast colors, black outlines or solid blocks.
- Space: tight but block-aligned, oversized elements, cropped imagery.
- Motion: hard cuts and big slides, 150-250 ms.
- Avoid: bold everywhere (no hierarchy); low-contrast color pairs.

### Edgy / brutal
- Neo-brutalism per NN/g: thick borders, hard offset solid shadows, blocky layout, bold colors, quirky type, mono/pixel retro nods; keep 2-3 colors, 24-32 px padding around thick borders, clear hover (underline/color shift).
- Raw brutalism: default-looking fonts, no polish, visible grid.
- Sound: harsh clicks, glitchy stabs (games).
- Avoid: sacrificing legibility; body text in a display face; same trick in every card.

### Techy / hacker
- Type: monospace for data and labels, a neutral sans for prose; size >= 13 px.
- Color: near-black, one accent (green/cyan/amber), dim gray text at >= 4.5:1.
- Space: dense but aligned, 1 px lines, ASCII/box frames.
- Motion: instant, typed/scanned reveals only when decorative and skippable; blinking cursor.
- Sound: keyboard ticks, low blips.
- Avoid: green glow over small text, fake terminal delays on real work, full-screen scanline flicker.
- Examples: Warp, Raycast (keyboard + density), classic CRT sci-fi in games.

### Dark / moody
- Color: layered near-blacks (not pure #000), desaturated colors, one warm or cold accent, soft glow for focal points; dark gray surfaces separate by luminance rather than shadows.
- Contrast: NN/g: light mode performs better for most people with normal vision, dark mode helps some low-vision users; offer both and do not force dark on a general audience. Dark is a good default for long-form reading, media, DAW/game tools; keep body text off pure white (rule of thumb) and above 4.5:1.
- Space: more air around text; larger sizes for small text since it is harder to read in dark (NN/g found small text much harder to read in dark mode at night).
- Motion: slow fades, vignette, fog; low-frequency pulses.
- Sound: low ambient drone, muffled UI clicks.
- Avoid: gray text on dark gray, saturated neon on black for body text.
- Examples: Buckshot Roulette style (dim room, one lit table), Blender and DAW dark panels.

### Retro
- Type: bitmap/pixel or period faces (80s extended sans, 90s system fonts).
- Color: limited palette (CGA/EGA, Game Boy greens, amber mono).
- Shape: hard pixels, bevels (90s UI), dithering, CRT scanlines kept subtle.
- Motion: stepped (steps()) or frame-based, no easing blur.
- Sound: chip/bit-crush blips.
- Avoid: mixing pixel sizes; smooth anti-aliased gradients on pixel UI; high-opacity scanlines over text.

### Futuristic
- Type: extended or geometric sans, thin hairlines, small caps labels, numerals as decoration.
- Color: cold neutrals with cyan/violet accents or white-on-black high-contrast; glow sparingly.
- Shape: thin outlines, chamfered corners, HUD brackets, grids.
- Motion: sweeps, scans, number counters, 250-500 ms ease-out.
- Sound: soft synth sweeps, low hum.
- Avoid: blue-purple gradient on a dark background (the generic AI look); glow on body text; motion that blocks input.

### Organic / natural
- Color: earth tones, greens, clay, sand; low-saturation with one natural accent.
- Shape: irregular blobs, soft curves, hand-drawn lines, textures of paper/linen.
- Type: humanist serif or soft sans.
- Motion: slow drifts, easing that feels weighted, 400-700 ms.
- Sound: wind, wood, water, quiet.
- Avoid: sharp edges, cold gray, harsh shadows.

### Professional / corporate
- Type: neutral sans (system or Inter-like), clear hierarchy, 16 px body.
- Color: blue/navy/slate with one accent, white background, status colors reserved for status.
- Space: even rhythm, consistent grid, clear forms and tables.
- Motion: minimal, 100-200 ms fades.
- Avoid: novelty effects, humor in errors, tiny controls, mixed alignments.
- Corporate does not mean generic: a distinct accent, type pair and icon style still give identity.

### "Cheap-looking" (causes, and fixes)
| Cause | Fix |
|---|---|
| Mixed icon sets/stroke weights | one icon family, one stroke weight |
| Default fonts or 3+ typefaces | 1-2 families, defined scale |
| Inconsistent radius/padding/gap | tokens + 8 px grid |
| Default blue links, pure #000 on #fff with default shadows | tuned neutrals, custom accent |
| Heavy drop shadows, gradients on everything, rainbow palettes | shadow with low opacity, 1 accent |
| Low-res or stretched images, stock photos | real or consistent art, correct aspect ratios |
| Misalignment by 1-3 px, text touching edges | align to grid, min 12-16 px padding |
| Placeholder/lorem copy, "Click here" | real copy, verb labels |
| Missing hover/focus/empty/disabled states | design all states ([[scenarios-and-states]]) |
| Laggy or janky animation | transform/opacity only, 60 fps |
| Clipped text, overflow, broken at other sizes | test small and large windows |

### Cluttered (and its fix)
- Causes: too many same-weight elements, borders around everything, 3+ alignment axes, competing accent colors, long lines.
- Fix: one primary per view, group by spacing not boxes, remove borders, cut to one accent color, tiered text (primary / secondary / tertiary by size and gray level), progressive disclosure (menus, details on demand).
- Do not just shrink text; remove things.

### Empty / sparse / bland
- Causes: no hierarchy, one font size, no focal point, flat gray surfaces, no imagery.
- Fix: one dominant element per view, size contrast 2-3x between heading and body, one signature color block or image, a texture or subtle gradient, real empty-state content with a next action, meaningful numbers/data shown.

### "Pop"
- Raise contrast between focal element and surroundings: accent color used once, the larger size, a lighter or darker surface, a hard shadow or outline, more whitespace around it.
- Motion: a short scale punch (1.0 to 1.05 to 1.0, 150-200 ms) or a glow on state change.
- Avoid: popping everything (nothing pops); saturating all colors.

### "Alive"
- Micro-feedback on every input (press, hover, focus), ambient low-key motion (breathing glow, idle sway 4-8 px, 3-6 s loops), responsive elements that follow the cursor slightly, sounds with pitch variation, data that updates visibly.
- Avoid: constant movement on text areas; loops that never pause (WCAG 2.2.2 needs a pause for long auto motion); anything ignoring reduced-motion.
- Games: add idle animation to menu characters, camera sway, particles drifting; sound layers (ambience + UI).

## Gotchas
- Words are relative: "clean" for a DAW plugin is denser than "clean" for a landing page. Confirm the reference product when ambiguous.
- Premium and minimal often fail by removing affordance; keep states visible.
- "More modern" usually means current templates; steer to identity instead.
- Sound claims in this note are (rule of thumb); test by listening. Game-sound details: [[game-menus-and-hud]].
- Dark mode is not a default feel (NN/g): treat it as a choice and offer a toggle for tools.

## Related
- [[color-and-type]] — palette and type rules behind each feel
- [[distinctive-design]] — turning a feel into a non-template web page
- [[plain-words-to-fixes]] — same lookup for sound feedback
- [[lt-spacing-systems]] — spacing numbers behind words like airy or cramped
- [[motion-and-timing]] — duration numbers behind snappy and smooth

## Sources
- NN/g Dark mode vs light mode: https://www.nngroup.com/articles/dark-mode/
- NN/g Aesthetic-usability effect: https://www.nngroup.com/articles/aesthetic-usability-effect/
- NN/g Neobrutalism: https://www.nngroup.com/articles/neobrutalism/
- NN/g Flat design: https://www.nngroup.com/articles/flat-design/
- web.dev RAIL (100 ms response, 16 ms frame): https://web.dev/articles/rail
- WCAG 2.2 contrast (minimum): https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- Laws of UX Doherty threshold: https://lawsofux.com/doherty-threshold/
- Not fetched (404): NN/g minimalism article. Product examples (Raycast, Linear, Duolingo, Animal Crossing, Warp) are from general knowledge, not re-verified.
