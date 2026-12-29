---
description: 'Choosing fonts: what each kind of typeface says (geometric, grotesk, humanist, serif, slab, mono, display, pixel) with free OFL picks, pairing rules, family and weight counts, variable fonts, system stacks (Segoe UI Variable), web font loading, fonts in games and licensing for apps. Read before picking or loading any font.'
tags: [ui-ux, layout, typography, fonts, licensing]
updated: 2026-12-03
---
# Choosing Fonts

Tags: **[src]** read this session, **[rule]** Claude's judgment, **[unverified]** from memory. License claim "OFL" was checked by confirming the family's `OFL.txt` exists in the google/fonts repo `ofl/` folder this session **[src: github.com/google/fonts]**.

## Recommendations
- Each product should get its OWN fonts and look. Below is a menu mapped to feel, never a house font. Check a list of fonts already used in the project before picking (see [[distinctive-design]]).
- Prefer OFL fonts from Google Fonts for anything shipped; they can be bundled in apps and games ([[color-and-type]]).
- 1-2 families, 2-3 weights per product. UI strings ASCII-only, so subsetting to Latin is safe; keep the glyph range your language support needs.

## How-to / examples

### Feel to font kind to free picks
| Feel | Kind | Free picks (license) | What it says |
|---|---|---|---|
| Neutral, tool-like, dense | Neo-grotesk / UI sans | Inter (OFL, variable: opsz 14-32, wght 100-900 **[src]**), IBM Plex Sans, Work Sans, Archivo, Rubik, Barlow (OFL) | competent, product software, dashboards |
| Modern, clean, friendly-tech | Geometric sans | Outfit, Manrope, Sora, Lexend, Figtree, DM Sans, Plus Jakarta Sans (OFL) | startup, SaaS, apps; Lexend reads easily |
| Characterful tech | Quirky grotesk | Space Grotesk, Bricolage Grotesque, Syne, Unbounded (OFL) | indie, creative, music tools, portfolios |
| Warm, human, approachable | Humanist / rounded sans | Nunito, Figtree, Rubik (OFL) | cozy, community, kids, restaurants |
| Editorial, trustworthy, premium | Serif | Fraunces, Newsreader, Lora, Source Serif 4, Playfair Display, DM Serif Display, Instrument Serif (OFL) | blogs, boutiques, luxury, long reading |
| Sturdy, retro, builder | Slab | Bitter (OFL) | trades, workshops, vintage |
| Technical, hacker, data | Monospace | JetBrains Mono, IBM Plex Mono, Space Mono (OFL) | code, logs, readouts, terminal skins |
| Poster, loud, sports | Condensed display | Bebas Neue, Oswald, Anton, Barlow Condensed (OFL) | headlines only, never body |
| Sci-fi, HUD | Techno | Orbitron, Chakra Petch (OFL) | game HUD titles; hard to read small |
| Pixel / retro game | Bitmap-style | Press Start 2P, Pixelify Sans, Silkscreen, VT323 (OFL) | 8-bit nostalgia; fixed size only |
Not verified: Roboto Slab path in google/fonts 404 under `ofl/robotoslab` (may live elsewhere), Ubuntu is under the Ubuntu Font Licence (`ufl/ubuntu`), not OFL **[src]**. Fontshare (Satoshi, General Sans, Clash Display) is free but its license page would not load; read the ITF Free Font License before shipping one **[unverified]**.

### Pairing rules
- One family in many weights beats two families. Pair only for a reason: heading personality + neutral body.
- Contrast the structure: serif display + sans body, or quirky grotesk + neutral sans. Do not pair two similar sans (Inter + Roboto looks like a mistake) [rule].
- Pair with similar x-height and proportions so sizes match at the same px **[src: Butterick point-size: same size looks different per font]**; set the second font 0-1 px off to compensate, using `font-size-adjust` where supported.
- Mono only for code, numbers and labels, not paragraphs.
- Display fonts (condensed, techno, script) only at 24+ px and for a few words.
- Max 2 families + 1 mono. Max 3 weights loaded for a phone ([[mobile-web-patterns]]).
- Google's pairing page body would not load; the above is Claude's judgment, consistent with [[color-and-type]].

### Weights and variable fonts
- Variable fonts expose axes: `wght`, `wdth`, `ital`, `slnt`, `opsz`; one file can replace several statics but a single variable file is often larger than one static weight, so they pay off with 3+ weights/styles **[src: web.dev font best practices, MDN]**.
- Windows ships Segoe UI Variable (axes weight 300-700 and optical size 8-36 pt) and Bahnschrift (weight, width) **[src: Microsoft Learn]**. Godot supports variable fonts via a FontVariation resource **[src]**.
- Use `font-optical-sizing: auto` so small and large text get the right design.
- Use the weight axis for hover/active, not for layout (weight change reflows text; use a hidden bold duplicate or `font-synthesis: none` + same-width trick) [rule].

### System font stacks
```css
:root {
  --font-ui: system-ui, "Segoe UI Variable Text", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --font-mono: ui-monospace, "Cascadia Code", Consolas, "SF Mono", Menlo, monospace;
}
```
- Windows 11 system font is Segoe UI Variable; in HTML you must name it in CSS for optical scaling to apply **[src: Microsoft Learn]**. `system-ui` is a performance win for body text ([[performance-and-a11y]]).
- Selawik is an open-source font metrically compatible with Segoe UI for apps on other platforms **[src]**. Segoe UI itself is not redistributable [unverified]; bundle Selawik or an OFL font instead.
- WPF/WinUI default: Segoe UI Variable. A custom font is fine for brand surfaces; keep system-like controls on the system font ([[software-by-type]]).

### Web font loading performance **[src: web.dev/articles/font-best-practices; MDN size-adjust]**
```css
@font-face {
  font-family: "Brand";
  src: url("/fonts/brand-var.woff2") format("woff2");
  font-weight: 100 900;           /* variable range */
  font-display: swap;             /* or optional for body */
  unicode-range: U+0000-00FF, U+0131, U+2000-206F;  /* latin subset */
}
@font-face {                       /* fallback tuned to cut layout shift */
  font-family: "Brand Fallback";
  src: local("Arial");
  size-adjust: 104%;               /* tune to match x-height */
  ascent-override: 92%; descent-override: 24%; line-gap-override: 0%;
}
body { font-family: "Brand", "Brand Fallback", system-ui, sans-serif; }
```
- WOFF2 only (about 30% smaller than WOFF; "use only WOFF2" per the 2022 Web Almanac) **[src]**.
- Subset (Latin fonts 100-1000 glyphs; CJK 10,000+), tools subfont, glyphhanger, pyftsubset; confirm the license allows subsetting and self-hosting **[src]**. OFL: subsetting or format conversion is a modification, so a Reserved Font Name cannot be kept **[src: OFL FAQ]**.
- `font-display`: `swap` (0 ms block, infinite swap) for brand/display, `optional` (100 ms block, no swap) for body to avoid shift, `fallback` in between **[src]**.
- Preload only the 1-2 critical files (preload ignores `unicode-range`); add `crossorigin`; preconnect third-party font hosts **[src]**.
- `size-adjust` scales glyphs and metrics of the fallback; `ascent-override`, `descent-override`, `line-gap-override` match line boxes (values come from measuring: use a tool like Fontaine or Capsize) **[src for size-adjust; override descriptors unverified: MDN pages truncated]**.
- Self-host instead of the Google Fonts CDN to skip a connection and a privacy question [rule].
- Replace icon fonts with SVG **[src]**.

### Fonts in games and apps
- **Godot 4**: formats TTF/OTF/WOFF/WOFF2, bitmap BMFont `.fnt` or image font. Import options: antialiasing grayscale (default) or LCD; hinting None / Light (default) / Full; subpixel positioning Auto/Disabled/1/2/1/4 px; **MSDF** gives crisp text at any scale with less large-size stutter but costs more at baseline and is blurrier small; for outlines set MSDF Pixel Range at least twice the outline size. Pixel fonts: texture filter Nearest, subpixel positioning Disabled, font size and control scale at integer multiples of the design size **[src: docs.godotengine.org gui_using_fonts]**. See [[godot4-patterns]].
- **Unity**: TextMeshPro with SDF font assets scales crisp; Dynamic vs Static atlas trade memory for coverage; bake only the glyphs used **[unverified]**.
- **Roblox**: `FontFace` and built-in families (Builder Sans, Gotham, etc.); custom fonts need asset upload; sizes in offset px or `TextScaled` with `UITextSizeConstraint` **[unverified: docs page 404]** ([[ui-and-feel]]).
- **JUCE**: embed the TTF as binary data, load a `Typeface`; fonts keep identical metrics across hosts only if bundled **[rule]** ([[juce-plugin-editor-ui-performance]]).
- **Licensing (OFL)** **[src: openfontlicense.org FAQ]**: embed in apps, games, PDFs, full or subset. Ship the copyright notice and license text for fonts you use. Cannot sell the font by itself, only bundled with software. Modified versions lose the Reserved Font Name. The license does not cover your artwork. Mobile apps: include the license text. Keep a `licenses/` folder in the repo.
- Commercial fonts (Adobe, MyFonts): desktop and app embedding licenses are separate from web licenses; check "app/game embedding" before buying **[rule]**.

## Gotchas
- A font-weight 600 request on a font with only 400/700 files gets synthesized or snaps; load the real weights.
- `font-display: swap` with a poorly matched fallback = visible jump; tune the fallback or use `optional`.
- Google Fonts `@import` blocks rendering; use `<link>` with preconnect or self-host.
- Pixel fonts at non-integer scale go blurry or uneven.
- Variable axis values outside the font's range are clamped silently.

## Related
- [[lt-type-scale-and-sizes]] — sizes to set these fonts at
- [[lt-line-height-length-and-tracking]] — spacing per font
- [[color-and-type]] — pairing and OFL summary
- [[distinctive-design]] — Typewolf and avoiding the repeat list
- [[performance-and-a11y]] — web perf budget
- [[game-menus-and-hud]] — game text sizing
- [[color-perception-and-contrast]] — thin weights need more contrast

## Sources
- https://raw.githubusercontent.com/google/fonts/main/ofl/inter/METADATA.pb (Inter axes, OFL)
- https://github.com/google/fonts (ofl/ directory listings checked per family)
- https://openfontlicense.org/ofl-faq/
- https://web.dev/articles/font-best-practices
- https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/size-adjust
- https://learn.microsoft.com/en-us/windows/apps/design/signature-experiences/typography (Segoe UI Variable, Selawik, Bahnschrift)
- https://docs.godotengine.org/en/stable/tutorials/ui/gui_using_fonts.html
- https://practicaltypography.com/point-size.html
- Blocked: fonts.google.com knowledge pages (JS shell), fontshare.com/licenses (no body), create.roblox.com text docs (404).
