---
description: 'Named visual styles (flat, material, glass, neumorphism, brutalism, skeuomorphism, Swiss, bento, Y2K, retro-futurism, terminal, editorial, clay, PSX/low-poly, pixel art, hand-drawn): defining traits, what they fit, when they age badly, accessibility risks, references. Read when choosing or naming a direction.'
tags: [ui-ux]
updated: 2026-12-03
---
# Style catalog

Pick a style for a reason (audience, product type, platform), then make it the product's own: change palette, type, and one signature element. Never ship a style at its default recipe. Plain-word translation: [[feel-vocabulary]]. Motion per style: [[motion-and-timing]].

Claims marked "(NN/g)" were read in the cited article. Unmarked trait lists are (rule of thumb) from common practice.

## Recommendations
- Desktop tools and launchers: flat 2.0 / Swiss / terminal / dark bento. Avoid glass and neumorphism as the base (cost + contrast).
- Games: choose by the game's world (PSX, pixel, hand-drawn, diegetic skeuomorphic) and let the UI match the art, not a web trend.
- Local business sites: editorial, Swiss, or hand-drawn with the business's own logo, not a SaaS template. See [[websites-by-type]].
- One style per product. A second style is allowed only as an accent (e.g. a brutalist badge in a flat UI) with one shared token set.
- Check text contrast against the real background (WCAG 4.5:1 normal, 3:1 large) before approving any style with texture, translucency or color blocks.

## Quick pick
| Need | Style | Avoid |
|---|---|---|
| Dense, fast, trustworthy tool | flat 2.0, Swiss, terminal | glass, neumorphism |
| Indie / creator / rebellious brand, landing page | neo-brutalism, Y2K, hand-drawn | corporate-sensitive audiences |
| Premium SaaS or dashboard overview | bento grid, restrained glass | dense data tables in glass |
| Game with a strong world | PSX, pixel, hand-drawn, skeuomorphic diegetic | generic web card UI |
| Editorial / local business / portfolio | editorial, Swiss | heavy effects |
| Music/audio plugin | skeuomorphic (knobs), flat dark with strong meters | tiny low-contrast labels |

## Styles
### Flat / flat 2.0
- Traits: solid fills, no gradients or heavy shadows, simple icons, color for hierarchy. Flat 2.0 adds subtle shadow, highlight, or layers for depth.
- Fits: nearly any app, utilities, system-feeling Windows tools.
- Ages badly when: fully flat with no signifiers.
- A11y: NN/g found weak signifiers make clickable elements hard to tell, slowing users over time. Keep buttons visibly button-like (fill, border, or underline), use action-oriented labels, avoid purely decorative effects like long shadows. (NN/g)
- Refs: Windows 11 Fluent controls, Linear.

### Material (Google Material Design)
- Traits: elevation by shadow and tonal color, 8 dp-ish grid, ripples, FAB, motion tokens. Material 3 adds tonal color roles and rounded shapes. See [[motion-and-timing]] for its token values.
- Fits: Android, cross-platform apps with a standard feel. Looks like "a Google app" if untouched.
- Ages badly when: used by default on a product that should have identity.

### Glassmorphism
- Traits: translucent panel (e.g. white 30% opacity), background blur (NN/g example 25 px keeps edges; 100 px blends everything), thin light border, soft shadow, vivid background behind.
- Fits: overlays, media players, music/OS-like surfaces, launchers over art; hero cards.
- Ages badly when: used on every surface; GPU cost on big blurred areas (rule of thumb).
- A11y: uneven contrast as the background changes under text; low-vision users need a way to turn transparency off. Check against the worst-case background, use more blur over busy images, offer a reduce-transparency fallback to solid color, use sparingly. (NN/g)
- Refs: Apple materials, Windows Acrylic.

### Neumorphism (soft UI)
- Traits: element same color as background, with paired light and dark soft shadows to look extruded or inset.
- Fits: concept shots, a single control cluster (a knob panel, a toggle). Rarely a full app.
- Ages badly: fast. A11y: low contrast between element and background, unclear pressed vs idle, weak focus (rule of thumb, widely cited). If used, add a visible border or accent color on active states and keep text 4.5:1.

### Brutalism / neo-brutalism
- Traits (NN/g on neobrutalism): high contrast, blocky layout, bold colors, thick borders, solid single-color hard offset shadows, no gradients, quirky bold type, generous whitespace, retro-computing nods (mono, pixel).
- Fits: indie products, creator tools, marketing pages (Gumroad is the NN/g example), game jam sites.
- Ages badly: when copied from a template; it reads as a trend.
- A11y: clashing vibrant pairs fail contrast; decorative display fonts hurt body text; without shadow/gradient, interactive elements get hard to spot; thick borders cause clutter. Fix: 2-3 bold colors, clean neutral body font, 24-32 px padding around thick borders, underline/color shift on hover, clear hierarchy. (NN/g)
- Pure brutalist web design (raw HTML look, default fonts) is a different, rougher thing.

### Skeuomorphism
- Traits: realistic materials, textures, shadows and gradients mimicking physical objects (knobs, leather, glass, metal).
- NN/g: helps when users face a new interaction and a familiar object maps clearly (folder, trash). Cons: clutter, heavier rendering, can look dated, clunky metaphors.
- Fits: audio plugins and instruments (knobs, VU meters), diegetic game UI (a gun, a table, a ledger), kids' apps.
- Ages badly when: textures are noise rather than function. Keep controls larger and labels high-contrast.
- Refs: classic analog-emulation plugin UIs; Buckshot Roulette's in-world props (diegetic UI).

### Swiss / International
- Traits: grid, strict alignment, a neutral grotesque (Helvetica-like), large type scale contrasts, flush-left ragged-right, few colors (often 1 accent + black/white), photos or numbers as visuals.
- Fits: portfolios, studios, docs, dashboards, local business sites that want credibility. Works at any size.
- Ages badly: rarely; risks blandness. Give it a distinct accent and a distinctive type pairing.
- Refs: siteinspire "Typographic" category.

### Bento grid
- Traits: modular rounded rectangles of different spans on a consistent grid, each card one idea, gap 8-16 px, radius 16-24 px, dark or light neutral surfaces with a single accent, mini-visuals inside cards.
- Fits: feature overviews, dashboards, portfolio about pages, product landing sections. Popularized by Apple keynote slides and many SaaS pages.
- Ages badly: it is now a common template look. Change the card content logic and shapes.
- A11y: keep the DOM and reading order logical; small text inside cards must keep contrast. See [[websites-by-type]].

### Y2K / cyber-pop
- Traits: chrome and gel gradients, bubbly shapes, glossy buttons, saturated cyan/magenta/silver, stars and sparkles, tech-optimism type (rounded or extended).
- Fits: music, fashion, youth brands, game launchers with attitude, event pages.
- Ages badly: tacky if applied to utility screens. A11y: gradients under text; keep body text on flat panels.

### Retro-futurism
- Traits: 70s-80s sci-fi: grids with horizon, neon lines, scanlines, CRT glow, chunky wide type, sunset gradients (synthwave) or analog cockpits (cassette-futurism: amber/green mono displays, physical switches).
- Fits: games, music, dev tools with personality.
- A11y: neon glow on dark is fine for contrast but glow on text blurs small sizes; flicker effects should be optional; cap scanline opacity (~5-10%, rule of thumb).

### Terminal / CLI / hacker
- Traits: monospace type, near-black background, green/amber/cyan single accent, 1 px borders, ASCII frames, blinking block cursor, keyboard-first, dense text rows.
- Fits: dev tools, launchers for modders, logs, power-user utilities. Raycast/Warp-like command UX.
- Ages badly when: used for general users who do not read dense mono. Keep size >= 13-14 px mono and line spacing generous. Do not fake typing delays on real actions.
- A11y: green-on-black glow, fine thin mono at small sizes.

### Editorial
- Traits: serif display with sans body (or reverse), large pull quotes, big photography, deliberate whitespace, column grids, drop caps, captions, hairline rules.
- Fits: portfolios, restaurants, galleries, local business sites with real photography, release/story pages.
- Ages badly: seldom. Needs real photos and copy: placeholder text kills it.

### Claymorphism
- Traits: soft 3D inflated shapes, double inner shadows plus outer shadow, pastel palette, round radii (24+ px), friendly.
- Fits: kids/casual apps, onboarding illustrations, mascots.
- Ages badly: heavy shadows cost paint; low contrast pastel text (rule of thumb).

### PSX / low-poly (games)
- Traits: low-res render (e.g. 320x240 up-scaled with nearest filter), affine texture warping, vertex jitter, dithering, limited palette, fog, no texture filtering, pixel fonts.
- Fits: horror, casino/dread, immersive-sim UIs; supports diegetic UI. Fits a Buckshot-Roulette-like Godot game: low-res viewport + dither shader (Godot SubViewport, stretch with nearest).
- A11y: low-res text is hard to read: keep dialogue/UI text at crisp native res layered above the low-res 3D; offer shake/jitter off.

### Pixel art (games and sites)
- Traits: integer scaling only, fixed palette (16-32 colors), 1 px outlines or none, bitmap font at integer multiples, nearest-neighbor filtering, no sub-pixel movement.
- Fits: indie games, retro tools, Discord-style communities.
- Ages badly: mixed pixel densities (mixels) and blurry scaling look broken. Check at 100%, 200%, 300%.

### Hand-drawn / illustrated
- Traits: wobbly lines, paper textures, marker or ink strokes, irregular shapes, hand lettering, limited ink-and-spot-color palette.
- Fits: local businesses with character (cafes, trades), kids, indie games, personal sites. Strong identity vs templates.
- Ages badly: when the illustration is stock or generated and inconsistent in stroke weight. Keep one stroke weight and one palette. Body text must stay a clean font.

## Gotchas
- A style is not a personality: two products in the same style still need different palette, type and one signature move.
- Mixing styles without shared tokens (radius, border width, shadow) is the top "cheap" cause ([[feel-vocabulary]]).
- Blur, large shadows and layered gradients are the most common perf hits on low-end hardware; test on the target machine ([[responsiveness-and-latency]]).
- Keep UI string literals ASCII in code even if the style uses decorative type.

## Related
- [[moody-game-art]] — PSX/low-poly done in practice
- [[distinctive-design]] — avoiding template looks on the web
- [[color-and-type]] — palette and type for the chosen style

## Sources
- NN/g Glassmorphism: https://www.nngroup.com/articles/glassmorphism/
- NN/g Neobrutalism: https://www.nngroup.com/articles/neobrutalism/
- NN/g Flat design: https://www.nngroup.com/articles/flat-design/
- NN/g Skeuomorphism: https://www.nngroup.com/articles/skeuomorphism/
- WCAG contrast: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- Material token values: https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md
- Everything not tagged (NN/g) is (rule of thumb); neumorphism, bento, Y2K, claymorphism, PSX, pixel traits were not verified against a source.
