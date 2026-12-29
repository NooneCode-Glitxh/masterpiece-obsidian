---
description: 'OKLCH color building, contrast thresholds, Refactoring UI color/hierarchy rules, type pairing and font licensing. Read before choosing a palette or fonts for any logo, UI or brand.'
tags: [design-art]
updated: 2026-12-03
---
# Color and type

## Recommendations
- Each product gets its own palette and fonts; do not reuse another app's.
- Define palettes in OKLCH (perceptual lightness), then check contrast numerically.
- Prefer OFL fonts (Google Fonts) for anything shipped: commercial, logo and app/game embedding are allowed.

## How-to / examples
### OKLCH
- Syntax `oklch(L C H / a)`: L 0-1 (use 0.1 not 10% inside calc), C from 0 (gray) up to roughly <0.37 in practice (limit varies by hue), H 0-360.
- Hue anchors: red ~20, yellow ~90, green ~140, blue ~220, purple ~320.
- Why not HSL: same "lightness" gives different perceived brightness across hues, so shade ramps look uneven. OKLCH keeps lightness consistent and hue stable when you change L or C (plain LCH shifts blue/purple hues).
- Fixed-L ramps: set the same L for all backgrounds/text tiers across hues; L >= 0.87 backgrounds keep black text readable (article's rule of thumb; still verify).
- Derive states from one source: `oklch(from var(--accent) calc(l + 0.1) c h)`.
- Gamut: out-of-range values get clipped (can shift hue). Ship an sRGB-safe value and a higher-chroma P3 value in `@media (color-gamut: p3)`.
- Tools named by the article: oklch.com (picker), Huetone (accessible palette generator), Color.js, culori.

### Contrast (WCAG 2)
| Item | AA | AAA |
|---|---|---|
| Normal text | 4.5:1 | 7:1 |
| Large text (>=18pt ~24px, or >=14pt bold ~18.5px per W3C) | 3:1 | 4.5:1 |
| UI components / graphics vs neighbors | 3:1 | - |

### Refactoring UI rules (palette and hierarchy)
- You need more colors than you think: define the shade ramps up front.
- Don't let lightness reduce saturation; greys can be tinted; avoid grey text on colored backgrounds.
- Don't rely on color alone for meaning.
- Hierarchy: de-emphasize secondary elements instead of enlarging primary ones; labels are a last resort.
- Use fewer borders (shadow, background contrast or spacing instead); start with too much whitespace, then tighten; define a spacing and a type scale; line-height proportional to size; deliberate letter-spacing.
- Depth: one light source; shadows convey elevation.
- Choose a personality for the interface, then limit choices.

### Type pairing (Google Fonts Knowledge, from search summaries)
- Pairing is guidelines, not rules. Pair like relatives: siblings share x-height, stroke contrast and width; cousins share less.
- One family can give enough contrast through size, case and tracking alone; a superfamily (e.g. sans + slab + serif members) often removes the need for a second typeface.
- Safe default: two typefaces max, one display/brand, one text.

### Font licensing (OFL)
- OFL fonts: usable commercially, in logos, posters, merch; bundling in games/apps allowed (mobile apps must include copyright + license text); your artwork is not under the OFL.
- Not allowed: selling the font standalone (must be bundled with software); modified versions can't use the Reserved Font Name.

### Two neutrals + one accent
- Start with two neutrals (one dark, one light). Clean, but flat on its own.
- Add **one** saturated accent used sparingly; it pulls the eye to what matters and makes the whole design feel alive. You need one color that stands out, not many.
- Example pairs: graphite black + pearl white + ultraviolet; petrol blue + bone white + lemon yellow; lemon white + espresso brown + poppy red.
- Use the accent only on the one or two things the eye should hit first (main button, key number, active state), not on decoration. Still check its contrast.

### 60-30-10, accent count, tinted grays, blur test
- **60-30-10:** about 60% neutral (background), 30% secondary (cards, sidebar), 10% accent. The 10% is for the one main action on the screen.
- A third color at the same weight as the other two makes the screen look cheap: shrink it to 10% or drop it.
- **Count the accent:** on more than about three elements per screen, nothing stands out.
- **Tint the grays:** mix about 4% of the accent hue into the neutrals so the screen feels warm or cool on purpose (in OKLCH: give the grays a tiny chroma at the accent's hue).
- **Blur test:** blur a screenshot of the screen; you should see three flat zones in roughly 60/30/10, not confetti.

### The default font is the first AI tell
- People spot the starter-template font stack before they read a word. Pick a face from the product's world: a bike repair shop wants a sturdy, warm workshop-sign face, not a bank's.
- **Load it for real** (self-hosted `@font-face` or a bundled file) so every visitor gets the same font. If the font is installed on your own PC, your screen hides a missing load and visitors get the fallback. Check in a browser profile or machine without the font, or in DevTools > Network that the font file downloads.
- **One family, two weights.** Build hierarchy from size and weight on the type scale: each kind of info (name, next item, time) gets its own step.

## Gotchas
- Figma had no official OKLCH support when the Evil Martians article was written; check current state before relying on it.
- Not every OKLCH value displays on every monitor.
- Fontshare ("Quality Fonts. Free.") license terms were not readable; check its license page before using a Fontshare font in a shipped product or logo.

## Related
- [[distinctive-design]] — same colour and type craft applied to web pages
- [[feel-vocabulary]] — plain words mapped to palette and type moves
- [[design-art-resources]] — palette, contrast and font tools
- [[logo-and-brand-process]] — brand kit needs these palette and type picks
- [[lt-choosing-fonts]] — fonts mapped to feel, loading and embedding licenses
- [[color-perception-and-contrast]] — why OKLCH and the contrast thresholds work

## Sources
- https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl (read)
- https://webaim.org/articles/contrast/ (read)
- https://www.refactoringui.com/ (read: tip list only, not the book)
- https://openfontlicense.org/ofl-faq/ (read)
- https://fonts.google.com/knowledge/choosing_type/pairing_typefaces (page body did not load; claims taken from search-result summaries only)
- TikTok by ryannaghib, "comment your thoughts!" (two neutrals + one accent), auto-captions read 2026-12-03.
- TikTok by designmotionhq, "Your third color looks cheap" (60-30-10, accent count, tinted grays, blur test), auto-captions read 2026-12-03.
- TikTok by designmotionhq, "Your app looks AI made. Blame the font", auto-captions read 2026-12-03 (promotes the paid UX Engine plugin; not bought).
