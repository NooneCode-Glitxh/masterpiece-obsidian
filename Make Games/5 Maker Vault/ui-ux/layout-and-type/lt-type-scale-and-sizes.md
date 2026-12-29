---
description: 'Font-size numbers: modular scale ratios and when each fits, size tables per role for web, Windows (Fluent), Material 3, Apple iOS/macOS/tvOS, plugin UIs and mobile, fluid type with clamp(), and minimum readable sizes. Read before picking any font size.'
tags: [ui-ux, layout, typography, type-scale]
updated: 2026-12-03
---
# Type Scale and Sizes

Tags: **[src]** read this session, **[rule]** Claude's judgment, **[unverified]** from memory. Sizes are CSS px / Windows epx / iOS pt / Material sp, which all map 1:1 at 100%.

## Recommendations
- One scale per product, 5-7 steps, defined once as tokens. Max 3-4 distinct sizes visible on one screen.
- Body text never below 16 px on web (also stops iOS zoom-on-focus, see [[mobile-web-patterns]]). Desktop app body 14. Game text sizes live in [[game-menus-and-hud]] (TV 26 at 1080p, PC 18).
- Hierarchy comes from size AND weight AND color, not size alone. Skip sizes that differ by less than ~1.125x; the eye reads them as a mistake.
- Each product picks its own ratio and fonts; do not copy another product's scale.

## How-to / examples

### Modular scale ratios (size = base x ratio^step)
| Ratio | Name | Step from 16 px (up 1 / 2 / 3 / 4) | Fits [rule] |
|---|---|---|---|
| 1.125 | major second | 18 / 20 / 23 / 26 | dense apps, plugin UIs, tables |
| 1.2 | minor third | 19 / 23 / 28 / 33 | most apps and mobile web; Utopia's small-screen scale |
| 1.25 | major third | 20 / 25 / 31 / 39 | blogs, docs, product sites |
| 1.333 | perfect fourth | 21 / 28 / 38 / 51 | marketing desktop; Utopia's large-screen scale |
| 1.5 | perfect fifth | 24 / 36 / 54 / 81 | posters, one-screen hero sites; too steep for apps |
| 1.618 | golden | 26 / 42 / 68 / 110 | display-only; headings jump too far |
Utopia's worked example: scale 1.2 at a 320 px viewport growing to 1.333 at 1500 px, interpolated by the browser **[src: utopia.fyi]**. A scale is a starting grid; round to whole pixels and nudge by eye (Material and Windows both hand-pick).

### Web (desktop / mobile)
Tailwind defaults (size / line-height) **[src: tailwindcss.com/docs/font-size]**: xs 12/16, sm 14/20, base 16/24, lg 18/28, xl 20/28, 2xl 24/32, 3xl 30/36, 4xl 36/40, 5xl 48/48, 6xl 60/60, 7xl 72/72, 8xl 96/96, 9xl 128/128.
Role table [rule, built on the above and on Butterick: body 15-25 px on web **[src]**]:
| Role | Desktop | Phone | Weight | Line-height |
|---|---|---|---|---|
| Display / hero | 56-72 | 36-44 | 600-800 | 1.0-1.1 |
| H1 | 40-48 | 30-34 | 600-700 | 1.1-1.2 |
| H2 | 30-36 | 24-28 | 600-700 | 1.2 |
| H3 | 22-24 | 20-22 | 600 | 1.3 |
| H4 / card title | 18-20 | 18 | 600 | 1.3-1.4 |
| Body | 16-18 (editorial 18-20) | 16-17 | 400 | 1.5-1.6 |
| Small / meta | 14 | 14 | 400-500 | 1.4-1.5 |
| Caption / label | 12-13 | 12-13 | 500 | 1.3-1.4 |
| Button | 14-16 | 16 | 500-600 | 1 to 1.25 (fixed height) |
| Code | 0.9em of body, 13-14 | 13 | 400 | 1.5 |
Editorial sites (blog) go bigger: body 17-20 px ([[websites-by-type]]).

### Windows desktop (Segoe UI Variable, epx size/line-height) **[src: Microsoft Learn typography]**
| Style | Size/line | Weight |
|---|---|---|
| Caption | 12/16 | Regular |
| Body | 14/20 | Regular |
| Body Strong | 14/20 | Semibold |
| Body Large | 18/24 | Regular |
| Subtitle | 20/28 | Semibold |
| Title | 28/36 | Semibold |
| Title Large | 40/52 | Semibold |
| Display | 68/92 | Semibold |
Weights Regular and Semibold only; no Bold or Italic in the ramp; sentence case; minimum 12 Regular / 14 Semibold; 50-60 characters per line. Segoe UI Variable has weight and optical-size axes (opsz auto-matches font-size, 8-36 pt). Use caption size for window title and command-button labels.

### Material 3 (sp, size/line-height, tracking) **[src: material-web token source v0_192]**
| Style | Size/line | Tracking | Weight |
|---|---|---|---|
| Display L / M / S | 57/64, 45/52, 36/44 | -0.25, 0, 0 | 400 |
| Headline L / M / S | 32/40, 28/36, 24/32 | 0 | 400 |
| Title L / M / S | 22/28, 16/24, 14/20 | 0, 0.15, 0.1 | 400, 500, 500 |
| Body L / M / S | 16/24, 14/20, 12/16 | 0.5, 0.25, 0.4 | 400 |
| Label L / M / S | 14/20, 12/16, 11/16 | 0.1, 0.5, 0.5 | 500 |
Tracking in px (token rem x 16). Weights for title/label medium and sizes cross-checked against developer.android.com Material text guide.

### Apple (pt size/leading, Large default)
| Style | iOS | macOS |
|---|---|---|
| Large Title | 34/41 | 26/32 |
| Title 1 | 28/34 | 22/26 |
| Title 2 | 22/28 | 17/22 |
| Title 3 | 20/25 | 15/20 |
| Headline | 17/22 semibold | 13/16 bold |
| Body | 17/22 | 13/16 |
| Callout | 16/21 | 12/15 |
| Subhead | 15/20 | 11/14 |
| Footnote | 13/18 | 10/13 |
| Caption 1 | 12/16 | 10/13 |
| Caption 2 | 11/13 | 10/13 medium |
**[src: Apple HIG typography]**. Default / minimum sizes: iOS 17 / 11, macOS 13 / 10, tvOS 29 / 23, visionOS 17 / 12, watchOS 16 / 12. tvOS styles (pt size/leading): Title 1 76/96, Title 2 57/66, Title 3 48/56, Headline 38/46, Callout 31/38, Body 29/36, Caption 1 25/32, Caption 2 23/30. Thin custom fonts: go larger than the minimums.

### Game UI
Do not restate; see [[game-menus-and-hud]]: TV 26 px at 1080p (52 at 4K), PC/VR 18, Deck smallest character 9 px high (recommend 12), Amazon 10-foot 28 px, user slider up to 200%. Pixel-art fonts must render at integer multiples of their design size (Godot, see [[lt-choosing-fonts]]).

### JUCE / plugin UIs [rule; text >= 11-12 px at 100% scale]
| Role | Size |
|---|---|
| Plugin title / preset name | 14-16, weight 600 |
| Section header | 11-12, all caps, +8% tracking |
| Knob/param label | 10-12 (never below 10 at 1x) |
| Value readout | 12-13, tabular numerals (monospace if font lacks them) |
| Tooltips, status bar | 11-12 |
Design on a base size on the 8 px grid and scale the whole editor ([[juce-plugin-editor-ui-performance]]); scale text with it, never fix pixel sizes in a resizable editor.

### Mobile
Body 16-17, never under 16 in inputs. iOS Body 17 / Material Body L 16. Tap labels 14-16. Captions >= 12. Support OS text-size settings (Dynamic Type, font scale up to 200%): rows grow in height, adjacent items stack **[src: Apple HIG layout]**.

### Fluid type with clamp()
`font-size: clamp(min, preferred, max)` where preferred = intercept + slope x vw.
Formula: slope = (maxSize - minSize) / (maxViewport - minViewport); intercept = minSize - slope x minViewport.
Worked: 16 px at 320 up to 20 px at 1280: slope 0.004167 = 0.4167vw; intercept 14.667 px = 0.9167rem.
```css
:root {
  --step-0: clamp(1rem, 0.9167rem + 0.4167vw, 1.25rem);   /* body: 16 -> 20 */
  --step-3: clamp(1.75rem, 1.1rem + 2.6vw, 3rem);           /* h1:   28 -> 48 */
}
h1 { font-size: var(--step-3); }
```
- Always include a `rem` term so browser zoom and user font settings still scale it (a pure `vw` size ignores them; WCAG 1.4.4 asks for 200% zoom) **[rule]**.
- Fluid for headings and hero text; body can stay fixed 16-18. App UIs (desktop windows) use fixed sizes per density, not fluid.
- Generators: utopia.fyi calculator, type-scale.com for ratio previews **[unverified: calculators not loaded this session]**.

### Minimum readable sizes
| Context | Minimum |
|---|---|
| Web body | 16 px |
| Web secondary text | 12-14 px; below 12 only for legal/tick labels [rule] |
| Windows | 12 Regular, 14 Semibold **[src]** |
| iOS / macOS | 11 / 10 pt **[src]** |
| tvOS | 23 pt **[src]** |
| Game TV / PC | 26 / 18 px at 1080p ([[game-menus-and-hud]]) |
| Plugin UI | 10-11 px, only for labels |
| Contrast | 4.5:1 normal, 3:1 large (18 pt / 14 pt bold) ([[color-perception-and-contrast]]) |

## Gotchas
- A 12 px light/thin weight fails where 12 px Regular passes; thin weights need a size bump.
- Hero `vw` text without a max line-height-aware size overflows on ultrawide.
- Setting `html { font-size: 62.5% }` breaks user font preferences; leave 100%.
- Windows Body 14 at 125% scale renders as 17.5 px physical; do not hand-round.
- Two sizes 1-2 px apart (15 and 16) look like a bug; merge them.

## Related
- [[lt-line-height-length-and-tracking]] — what to pair with each size
- [[lt-choosing-fonts]] — which face to set these in
- [[lt-component-spacing-specs]] — text size per component
- [[color-and-type]] — pairing and licenses
- [[game-menus-and-hud]] — game text minimums
- [[software-by-type]] — Windows conventions summary
- [[distinctive-design]] — type hierarchy in web CSS

## Sources
- https://learn.microsoft.com/en-us/windows/apps/design/signature-experiences/typography
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/v0_192/_md-sys-typescale.scss
- https://developer.apple.com/design/human-interface-guidelines/typography
- https://tailwindcss.com/docs/font-size
- https://utopia.fyi/blog/designing-with-fluid-type-scales/
- https://practicaltypography.com/point-size.html
- https://developer.apple.com/design/human-interface-guidelines/layout (Dynamic Type behavior)
- Blocked/not read: m3.material.io type pages (JS shell), type-scale.com not loaded, Smashing clamp article (404).
