---
description: 'Text detail numbers: line-height by size, line length (45-75 characters), letter-spacing rules, paragraph spacing, weights between levels, tabular numerals for changing numbers, truncation and wrapping. Read when text feels cramped, loose, wide or jumpy.'
tags: [ui-ux, layout, typography, line-height, tracking]
updated: 2026-12-03
---
# Line Height, Length and Tracking

Tags: **[src]** read this session, **[rule]** Claude's judgment, **[unverified]** from memory.

## Recommendations
- Unitless `line-height` in CSS, never `px` on inheriting text (Butterick: set line-height preferably without units **[src]**).
- Body line length about 45-75 characters; never let prose run edge to edge on a wide monitor.
- Numbers that change (timers, meters, prices, FPS, scores) use tabular numerals so the layout does not jitter.
- Tracking rules: tighten big headings, loosen all-caps and tiny labels, leave body at 0.

## How-to / examples

### Line height by size
Rule of the Refactoring UI school: line-height and font size are inversely proportional; small text gets taller lines, large text shorter **[src: refactoringui.com line-height tip]**. Butterick: 120-145% of point size, and fonts that look small at a given size want less **[src: practicaltypography.com/line-spacing]**.
| Text size | Line-height (x) | Examples |
|---|---|---|
| 11-13 | 1.35-1.5 | Windows Caption 12/16 (1.33), M3 Body S 12/16, Apple Footnote 13/18 (1.38) |
| 14-16 body | 1.4-1.6 | Tailwind base 16/24 (1.5), M3 Body L 16/24, Windows Body 14/20 (1.43) |
| 18-20 | 1.4-1.5 | Tailwind lg 18/28 (1.56), xl 20/28 (1.4) |
| 24-32 | 1.25-1.35 | Tailwind 2xl 24/32, Windows Title 28/36 (1.29) |
| 36-56 | 1.1-1.2 | Tailwind 4xl 36/40 (1.11), 5xl 48/48 (1.0) |
| 60+ | 0.95-1.1 | Tailwind 6xl+ 1.0 |
- Long-form reading: 1.5-1.7 (sample sites, blogs: [[websites-by-type]]).
- All-caps lines and single-line labels: line-height can be 1; set the container height instead.
- Dark text on light needs slightly less than light on dark; add about 0.05 for light-on-dark [rule].
- WCAG 1.4.12: layouts must survive user overrides of line-height 1.5, paragraph spacing 2x, letter spacing 0.12em, word spacing 0.16em without clipping **[src: w3.org text-spacing]**. Test by applying them.

### Line length (measure)
| Source | Number |
|---|---|
| Butterick | 45-90 characters per line including spaces (2-3 lowercase alphabets) |
| Windows | 50-60; avoid under 20 or over 60 **[src: Microsoft Learn]** |
| Refactoring UI-derived notes | 45-75 [src: secondhand via search] |
| Vault default | `max-width: 65ch` ([[distinctive-design]]) |
| Phone | 35-45 is fine ([[mobile-web-patterns]]) |
| NN/g page | 404, not read |
- Count in characters, not pixels. `ch` is the width of "0", so 65ch is about 70 average characters.
- Wide screens: cap the text column, do not widen it; fill the rest with margin, an aside or a second column.
- Captions, table cells, UI labels are exempt, but do not exceed 20-40 characters in a button or tab.
- Narrow columns (under 30 characters) with justified text make rivers; keep ragged-right (flush-left) **[src: Windows left-align]**.

### Letter-spacing (tracking)
| Case | Value | Source |
|---|---|---|
| Body lowercase | 0 (Butterick: normally none; some below ~9 pt) | [src] |
| All caps, small caps | +5% to +12% (`0.05em` to `0.12em`), more at small sizes | [src: practicaltypography.com/letterspacing] |
| UI caps labels (11-12 px) | `0.08em` | [rule] |
| Large display lowercase (40+) | -1% to -3% (`-0.01em` to `-0.03em`); remove tracking at large sizes is common | [src]/[rule] |
| Hero 72+ | -0.03em to -0.04em | [rule] |
| Material 3 tokens | Display L -0.25 px, Body L +0.5, Body M +0.25, Body S +0.4, Label L +0.1, Label M/S +0.5, Title M +0.15, Title S +0.1 | [src: material-web tokens] |
- Do not letterspace lowercase body text for "style"; it hurts reading.
- Apple's system font adjusts tracking by size automatically (optical sizes); with a variable font that has an `opsz` axis, leave `font-optical-sizing: auto` and tracking alone **[src: Apple HIG, Microsoft Learn]**.
- Never negative tracking on small text.

### Paragraph spacing
- [rule] Space between paragraphs = 0.75-1x the line-height (12-24 px at 16/24), or a first-line indent of about 1-2 em, never both. Windows uses 12 epx between a title and body **[src]**.
- Headings: more space above than below (about 1.5-2x) so they bind to the text they introduce: H2 margin-top 40-48, margin-bottom 12-16 at 16/24 body [rule].
- WCAG tolerance: layouts survive paragraph spacing of 2x font size **[src]**.
- Lists: 4-8 between items, 16 before and after the list.

### Weights and contrast between levels
- Windows ramp uses only Regular and Semibold; titles Semibold **[src]**. Material: Regular for body and headlines, Medium for labels/titles **[src]**.
- Use 2-3 weights per product ([[lt-choosing-fonts]]). Steps between neighbouring levels at least 200 apart (400 vs 600, not 400 vs 500) or the difference reads as accident [rule].
- Hierarchy order of tools: size, then weight, then color/opacity (60-70% text color for secondary), then case. Avoid italic for UI emphasis (Windows excludes it, accessibility for dyslexia **[src]**).
- Do not use pure bold on every label; pick one strong level per block.

### Tabular numerals
```css
.num, .timer, .price, td.num { font-variant-numeric: tabular-nums; }       /* equal-width digits */
.stat { font-variant-numeric: tabular-nums slashed-zero; }                  /* meters, IDs */
```
- WPF: `Typography.NumeralAlignment="Tabular"` on a TextBlock with a font that supports it (Segoe UI Variable does; verify per font) **[unverified]**.
- Fonts without a `tnum` feature: use a monospace for the value only (JetBrains Mono, IBM Plex Mono: see [[lt-choosing-fonts]]).
- Right-align numeric columns; keep the unit in smaller type to the right or in the header.
- Animated counters: reserve width (`min-width: 6ch`) so the neighbours do not shift.

### Truncation and wrapping
- Windows: ellipsis in most cases, clip only rarely; use ellipsis when the container has no differentiating background or there is a "see more" link **[src]**.
- One line: `overflow: hidden; text-overflow: ellipsis; white-space: nowrap;` and show full text in a tooltip or on focus.
- Multi-line: `display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden;` (`line-clamp` standard is coming; vendor form still works) **[unverified]**.
- Headings: `text-wrap: balance` (up to ~6 lines in most browsers) to avoid one-word last lines; body: `text-wrap: pretty` **[unverified: support varies]**.
- Long words/URLs/user names: `overflow-wrap: anywhere` in flex/grid children; flex needs `min-width: 0`.
- Truncate the middle for paths and file names ("Documents\...\project.json") with the extension kept [rule].
- Design each text slot for double-length strings (German, long player names): do not size a button to its English label alone [rule].
- WPF: `TextTrimming="CharacterEllipsis"`, `TextWrapping="WrapWholeWords"`. Roblox: `TextTruncate = Enum.TextTruncate.AtEnd`, `UITextSizeConstraint` for min/max.

## Gotchas
- `line-height: 24px` on a parent breaks when a child is 36 px type; use unitless.
- Tight display line-height (1.0) clips descenders if `overflow: hidden` is set on the heading.
- `letter-spacing` in `px` does not scale with font size; use `em`.
- Fake bold from a missing weight file looks smeared; load the real weights.
- Tabular numerals do not exist in every font; check specimens before relying on them.

## Related
- [[lt-type-scale-and-sizes]] — sizes these rules attach to
- [[lt-choosing-fonts]] — fonts with tabular figures, optical sizes
- [[lt-spacing-and-type-checklist]] — quick review
- [[distinctive-design]] — Butterick-based web defaults
- [[color-perception-and-contrast]] — contrast at small sizes

## Sources
- https://practicaltypography.com/line-spacing.html (120-145%)
- https://practicaltypography.com/line-length.html (45-90 characters)
- https://practicaltypography.com/letterspacing.html (5-12% caps)
- https://practicaltypography.com/point-size.html (web 15-25 px)
- https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html (1.5 / 2 / 0.12 / 0.16)
- https://learn.microsoft.com/en-us/windows/apps/design/signature-experiences/typography (50-60, ellipsis, weights)
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/v0_192/_md-sys-typescale.scss (tracking tokens)
- https://tailwindcss.com/docs/font-size (line heights)
- https://refactoringui.com/previews/line-height-is-proportional (inverse proportion; seen via search summary)
- Blocked: nngroup.com line-length pages (404), practicaltypography.com paragraph-spacing (404).
