---
description: 'How color is actually seen: luminance vs hue, why OKLCH/OKLab beat HSL, simultaneous contrast, color-blindness types and rates, and what WCAG 2 vs APCA contrast numbers measure. Read when picking palettes, fixing contrast, building status colors, or judging colors in context.'
tags: [perception]
updated: 2026-12-03
---
# Color perception and contrast

The existing [[color-and-type]] note has the OKLCH syntax and the WCAG table. This one is the why: what the eye does with color, so palette and contrast decisions stop being guesses.

## How-to / examples

### Luminance carries the structure, hue carries the label
- Edges, shape, text legibility and depth are read mostly from luminance (light-dark) differences. Hue differences add category and mood but are weak for fine detail (Ware's standard result; not re-checked in this session).
- Test: desaturate the screenshot. If hierarchy, text or the focal object vanishes, the design relied on hue. Fix with lightness, not more saturation.
- Two colors at the same luminance (e.g. a saturated red text on a green of equal brightness) vibrate and are hard to read even at "different" hues. Never pair equal-lightness colors for text on background.
- Green-yellow looks brightest at equal saturation; pure blue looks darkest. WCAG's relative luminance weights this: L = 0.2126 R + 0.7152 G + 0.0722 B on linearized sRGB.

### Perceptual uniformity: use OKLCH/OKLab for ramps
- Oklab (Ottosson): L = perceived lightness, a = green-red, b = blue-yellow; chroma = sqrt(a^2 + b^2), hue = atan2(b, a). Its stated goal is adjusting lightness, chroma and hue independently.
- Problems it fixes: CIELAB predicts hue poorly, especially blue (blending white with blue drifts purple); HSV/HSL lightness is far off (yellow, cyan, magenta look much lighter than red and blue at the "same" V/L).
- Practical: build ramps by stepping L at fixed hue/chroma, so step 3 of the blue ramp and step 3 of the orange ramp have the same perceived weight. State colors (success, warning, error) at the same L look like a family. Syntax and gamut notes: [[color-and-type]].
- For game art and palettes: choose values (L) first, then hues; check the grayscale version still reads.

### Simultaneous contrast: a color depends on its surround
- A gray patch looks lighter on black and darker on white; a gray strip on a colored field takes a slight tint of the opposite color (Chevreul, 1839). Strength depends on surround size, separation and luminance difference.
- Applied: judge a color in the real context, never on a swatch. A button that looks right on the mockup background looks different inside a card. A logo color shifts between a light and dark page: test both.
- Dark UI: text and icons look lighter against dark than their value suggests, and WCAG-passing pairs can still glare; thin light text on near-black halates for many readers (see APCA below). Use off-white (not #fff) on near-black and weights above thin.
- Palette design: borders and dividers can be dropped when two adjacent surfaces differ by a small L step; the contrast does the edge work.

### Color blindness: design for it by default
- Red-green deficiency affects about 8% of men and 0.5% of women of Northern European descent (Wikipedia); Colour Blind Awareness gives about 1 in 12 men and 1 in 200 women. Tritan (blue-yellow) is under 0.01% in total.
- Male rates per Wikipedia's epidemiology table: protanopia 1.3%, protanomaly 1.3%, deuteranopia 1.2%, deuteranomaly 5.0% (the most common). The same article's prose also says protans 2% and deutans 6%; the sources do not agree to the decimal, so say "about 8% of men in total".
- Protan/deutan confusions: red/green, orange/green, brown/green, blue/purple, pink/gray. Colour Blind Awareness notes problems can occur across the spectrum, including dark colors read as black.
- Rules: never encode state with red vs green alone. Add a second channel: icon shape, label, position, pattern, or a large luminance gap between the two. Chart series: vary lightness and line style, add direct labels.
- Check with a simulator (Chrome DevTools > Rendering > emulate vision deficiencies; Blender and Photoshop have filters) before shipping status colors, rarity tiers, team colors, minimaps, mix meters.
- Games: let the player swap team/enemy colors or choose a palette; see [[game-onboarding-and-accessibility]].

### Contrast standards: what the numbers measure
| | WCAG 2.x ratio | APCA (Lc) |
|---|---|---|
| Formula | (L1 + 0.05) / (L2 + 0.05), L = relative luminance; 1:1 to 21:1 | Perceptual lightness contrast, about Lc 0 to 105+, polarity-aware (dark text on light vs light on dark differ) |
| Thresholds | 4.5:1 normal text, 3:1 large text and UI components, 7:1 and 4.5:1 for AAA | Lc 90 preferred body, 75 minimum body, 60 content text, 45 headlines, 30 minimum for other text, 15 non-text minimum (font size/weight dependent) |
| Status | Current legal/standard target (WCAG 2.2) | Candidate for WCAG 3 (still in development); not a legal standard |
- WCAG 2's 4.5:1 comes from ANSI's 3:1 times 1.5 to account for roughly 20/40 acuity, the typical acuity of someone about 80 (W3C Understanding doc). Computed ratios must not be rounded (4.499 fails).
- APCA's critique of WCAG 2: it is a pass/fail ratio that ignores size and weight, and it overstates contrast for dark colors, so dark mode can pass at 4.5:1 and still be hard to read.
- Working method: meet WCAG 2 AA (it is the one auditors and clients cite), then sanity-check text with APCA, especially dark mode, small text and thin weights. If they disagree, trust your eyes on a real screen at real size and make the stricter one pass.

### Applied examples
- **UI:** disabled controls need to read as disabled but still be findable; APCA Lc 30 is the "other text" floor. Placeholder text under that is invisible to many users.
- **Games:** enemy/friend tags need a luminance difference from the environment, not only a hue difference; outline plus fill beats fill alone on busy backgrounds.
- **Audio plugin UI:** meters with green-yellow-red zones add tick marks or a numeric readout; a low-light studio makes dark UIs with blinding white text worse (reduce peak white).
- **Art:** 1-bit/value study first. Limited palettes feel cohesive when lightness is controlled; warm light with cool shadow gets its depth from the hue shift plus the value gap.

## Gotchas
- Screen gamut and brightness differ. A color checked on one monitor is not the same on a phone or in a dim room; check one phone.
- Saturated blue on black has low luminance and looks vibrating or thin; lift its L.
- "Looks fine to me" is evidence only for your own eyes and screen. Contrast fails show up for older readers and bright-sun phones first.
- APCA values are not interchangeable with ratios; do not convert between them with a formula.
- Opacity-based text colors over varying backgrounds make contrast unpredictable; compute contrast against the actual composite.

## Related
- [[color-and-type]] — OKLCH syntax, WCAG table, palette recipes
- [[gestalt-and-visual-hierarchy]] — luminance as the main hierarchy channel
- [[game-onboarding-and-accessibility]] — colorblind options in games
- [[performance-and-a11y]] — contrast on client sites
- [[style-catalog]] — styles that fail contrast most often (glass, neumorphism)
- [[lt-choosing-fonts]] — weights and sizes that hold up at low contrast
- [[moody-game-art]] — dark palettes that keep luminance contrast

## Sources
- WCAG 2.2 Understanding Contrast (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html (checked 2026-12-03)
- APCA, Why APCA: https://git.apcacontrast.com/documentation/WhyAPCA (checked 2026-12-03; page dated 2022-23, WCAG 3 status may have moved)
- Ottosson, A perceptual color space for image processing (Oklab): https://bottosson.github.io/posts/oklab/ (checked 2026-12-03)
- Wikipedia, Simultaneous contrast: https://en.wikipedia.org/wiki/Simultaneous_contrast (checked 2026-12-03)
- Wikipedia, Color blindness (epidemiology): https://en.wikipedia.org/wiki/Color_blindness (checked 2026-12-03)
- Colour Blind Awareness: https://www.colourblindawareness.org/colour-blindness/ (checked 2026-12-03)
