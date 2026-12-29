---
description: 'Grids and alignment: 12-column grids, gutters and margins per breakpoint, max content widths, what lines up with what (left edges, baselines, icon-to-text, label-to-input), optical alignment (icons, play triangle, round shapes, hanging punctuation), baseline grids. Read when placing blocks or fixing "looks off by a bit".'
tags: [ui-ux, layout, typography, alignment, grid]
updated: 2026-12-03
---
# Alignment and Grids

Tags: **[src]** read this session, **[rule]** Claude's judgment, **[unverified]** from memory.

## Recommendations
- Left-align text and stacked blocks to one shared left edge. Center only short things (a hero line, text under an icon). Windows says the same: left by default, center only in rare cases like text below icons **[src: Microsoft Learn typography]**.
- Tokens in one place, 8 px grid. Alignment errors of 1-3 px are the top "looks amateur" tell ([[feel-vocabulary]]).
- A component's edge is its visible edge, not its hit area. Padded hit areas must not shift the visual alignment.

## How-to / examples

### Column grids
- 12 columns is the common web frame because it divides into halves, thirds, quarters and sixths. Gutters are multiples of the base unit and may change at breakpoints; margins may be fixed or percentage **[src: Fluent 2 layout]**.
- [rule] Defaults: gutter 16 on phone, 24 on tablet, 24-32 on desktop. Margin 16 / 24 / 32-48 (or auto beyond max width).
- Fluent breakpoints (viewport): small 320-479, medium 480-639, large 640-1023, x-large 1024-1365, xx-large 1366-1919, xxx-large 1920+ **[src: Fluent 2]**.
- Primer: 320, 544, 768, 1012, 1280, 1400 **[src: primer.style size]**.
- Windows app window classes: small up to 640, medium 641-1007, large 1008+ epx. Design for the window, not the monitor **[src: Microsoft Learn]**.
- Android/Material window classes (width dp): compact < 600, medium 600-839, expanded 840-1199, large 1200-1599, extra-large 1600+ **[src: developer.android.com]**.
- Columns by class [rule, Material convention, **unverified**]: 4 compact, 8 medium, 12 expanded and up.
- tvOS grid: gutter 40 pt, min row gap 100 pt; item widths 860 (2 col), 560 (3), 410 (4), 320 (5), 260 (6), 217 (7), 184 (8), 160 (9) **[src: Apple HIG layout]**. Keep partially visible items symmetrical at both edges.

### Max content widths
| Content | Width | Source |
|---|---|---|
| Reading text | 45-90 characters, `max-width: 65ch` sits inside | Butterick; see [[lt-line-height-length-and-tracking]] |
| Windows reading text | 50-60 characters | Microsoft Learn |
| Page container (marketing/app) | 1200-1280 px | [rule]; Primer's top breakpoints are 1280 and 1400 |
| Dashboard/app shell | fluid, cap at 1600 px if content is prose or cards [rule] | |
| Forms | 480-640 px single column [rule]; Primer overlays: 320 small, 480 medium, 640 large | primer.style |
| Modal/dialog | 320-640 [rule] | |
```css
.container { width: min(100% - 2*var(--space-4), 1200px); margin-inline: auto; }
.prose { max-width: 65ch; }
.grid { display: grid; grid-template-columns: repeat(12, 1fr); gap: var(--space-5); }
```

### What lines up with what
1. **Left edges.** Heading, body, field labels, buttons in a column share one left edge. A card's text aligns with sibling cards' text, not with the card edge.
2. **Text baselines.** Items in a row (a label and its value, a title and a right-aligned action, a price next to a name) align by first-line baseline, not by box top or center. CSS: `align-items: baseline`. WPF: set a common `VerticalAlignment` and matching `LineHeight`, or use a Grid row with `SharedSizeGroup`.
3. **Icon and text.** Icon center = center of the first line box (text line-height 20 with a 16 icon: 2 px above and below). Gap icon to text 4-8 px (4 at 12-14 px text, 8 at 16+). Multi-line text: icon aligns to the first line, not the block center.
4. **Label and input.** Default: label above the control, left aligned, 8-12 px gap (Windows: 12 control to label, 8 control to header **[src]**). Side-by-side labels only in dense settings: fixed label column (120-160 px), labels left-aligned (right-aligned labels is a legacy desktop style, fine in tight forms).
5. **Numbers.** Right-align numeric columns and use tabular numerals so digits stack ([[lt-line-height-length-and-tracking]]).
6. **Buttons in a row.** Same height, bottom/top edges aligned; primary action on the side the platform expects. Windows dialogs: affirmative (primary) button leftmost, safe Close rightmost **[src: Microsoft Learn dialogs]**. Web and macOS: primary on the right [rule]. Pick per platform, never mix in one app.
7. **Indent = hierarchy.** Aligned items read as related; indented items read as subordinate **[src: Apple HIG layout]**. Windows expander: child controls indented 48 epx, controls right-aligned with 16 to the expander button **[src]**.
8. **Edges of a row of cards** equal height; align card internals (title, meta, button) to shared lines with `display: grid; grid-template-rows: subgrid` or fixed rows.
9. **Window edge.** Same padding on all sides of the content, or deliberately more at the top. 1 px mismatch with a sidebar divider shows.

### Optical alignment (when the math is wrong)
[rule unless noted]
- **Play triangle**: the geometric center looks left-heavy. Shift right about 8-12% of its width (a 16 px triangle moves 1-2 px).
- **Circles and round icons**: overshoot a flat neighbour's edge by about 1-3% (an icon circle 1 px larger than the square next to it) so it looks the same size.
- **Icons in a 24 box**: draw inside a 20-22 live area; Fluent pads icons with 2/6/10 steps onto the 4 grid **[src]**. Size the box, not the glyph, when aligning.
- **Text next to a boxed element**: text side bearing adds 1-2 px on large type. Pull large headlines left with `margin-left: -0.05em` (about -2 to -4 px) so the stem aligns with the body below.
- **Hanging punctuation**: opening quotes and bullets hang outside the text block so letters align. CSS `hanging-punctuation: first` works only in Safari **[unverified]**; elsewhere use `text-indent: -0.4em` on the first line of a quote.
- **Centered text in a button**: Caps-only labels sit high (no descenders): add 1 px top padding, or use `text-box-trim` where supported **[unverified]**.
- **Vertical centering of mixed content**: check by eye at 100% and 150% scale; subpixel rounding moves 1 px.

### Baseline grids
- A baseline grid makes all line-heights multiples of one unit (4 or 8). Windows ramp is built this way: 12/16, 14/20, 18/24, 20/28, 28/36, 40/52, 68/92, every line height a multiple of 4 **[src]**.
- [rule] On the web, set body line-height to 24 (16 x 1.5) and use 24 / 48 / 72 as vertical spacing so paragraphs and headings sit on one rhythm. Every Layout builds all space as multiples of the line height (1.5 x font size) **[src: every-layout.dev modular scale]**. Do not chase it for headings; give big headings their own line-height and round the block height to the grid.
- In apps, a 4 px baseline grid is enough: pick line-height and padding so a row height is a multiple of 4 (row 40 = 20 line + 10 + 10).

## Gotchas
- `align-items: center` on text beside an icon centers the box, not the baseline: with font descent it sits 1 px off.
- Flex children with long text need `min-width: 0` or they push the alignment edge out.
- Mixed `px` and `rem` paddings drift when the user changes text size.
- Centered paragraph blocks over 3 lines read badly; left-align.
- Different icon packs have different built-in padding; pick one pack ([[icon-systems]]).
- Subpixel text positions in WPF (use `UseLayoutRounding="True"`, `SnapsToDevicePixels`) or 1 px lines look fuzzy.

## Related
- [[lt-spacing-systems]] — the gap values
- [[lt-page-and-screen-layouts]] — blueprints that use these grids
- [[lt-type-scale-and-sizes]] — line heights that make the baseline grid
- [[gestalt-and-visual-hierarchy]] — alignment as grouping signal
- [[websites-by-type]] — layout per site type

## Sources
- https://fluent2.microsoft.design/layout (12-col, breakpoints, base unit 4)
- https://primer.style/foundations/primitives/size (breakpoints, overlay widths)
- https://learn.microsoft.com/en-us/windows/apps/design/layout/screen-sizes-and-breakpoints-for-responsive-design
- https://learn.microsoft.com/en-us/windows/apps/design/basics/content-basics (expander 48/16, label gaps)
- https://learn.microsoft.com/en-us/windows/apps/design/signature-experiences/typography (left align)
- https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes (dp classes)
- https://developer.apple.com/design/human-interface-guidelines/layout (tvOS grids, alignment/indent)
- https://every-layout.dev/rudiments/modular-scale/ (line height as unit)
- https://practicaltypography.com/line-length.html (45-90 characters)
