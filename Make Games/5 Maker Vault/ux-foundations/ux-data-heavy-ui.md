---
description: 'Designing tables, lists vs cards, dashboards and KPI tiles, chart choice, and game stat overlays (item and stat trackers): alignment, density, sorting/filtering, sticky headers, hierarchy. Read when a screen is mostly numbers or rows.'
tags: [ux-foundations, tables, dashboards]
updated: 2026-12-03
---
# Data-heavy UI

For a dashboard or tracker, the job is "answer a question at a glance, then let me dig". Type-level layouts are in [[software-by-type]] (Dashboards and monitoring); chart color rules are in the dataviz skill.

## How-to / examples

### Tables
| Rule | Why |
|---|---|
| Left-align text, right-align numbers (and align decimals) | Digits line up so size compares at a glance |
| Header alignment matches its column | Header floats over data otherwise |
| Use tabular (monospaced digit) numerals: `font-variant-numeric: tabular-nums` | Numbers do not jitter when they update |
| Row height: compact about 32 px, default about 40-48 px, with a density toggle if users live in it | Judgment values, not from a standard; touch targets still need 24 px min (see [[ux-accessibility-beyond-contrast]]) |
| Default sort by the most useful column; show sort arrow; click header to sort | NN/g: make sorting easy [src] |
| Sticky header (and first column if wide) | NN/g: freeze header rows and columns when the table is larger than the screen [src] |
| Zebra stripes, hover highlight or thin borders to keep place | NN/g [src] |
| 1 or 2 inline row actions; more go in a "..." menu; bulk actions via checkboxes with Select all | NN/g row actions guidance [src] |
| Order columns by importance, keep related columns adjacent | NN/g [src] |
- Pagination vs infinite scroll: use pagination or "load more" when users need to find a place again or reach a footer; use virtualized scrolling for very long lists to stay fast (priority is latency, see [[responsiveness-and-latency]]).
- Empty and loading states: skeleton rows while loading, a clear sentence when no rows, filter chips that can be cleared (see [[scenarios-and-states]]).
- Filters: show active filters as removable chips and a count ("12 of 340"). A filter UI deep guide from NN/g was not reachable (404); use the chips pattern as judgment.

### Lists vs cards
| Use | When |
|---|---|
| Table or list | Compare items on the same attributes; scan and sort; many rows |
| Cards | Items are mixed media (image-led), few attributes, browsing not comparing (mods, projects, menu items) |
| Compact list with thumbnail | Middle ground: file browser, mod list, match history |
- Cards in a grid of different heights make scanning slow; keep fixed aspect ratios.

### Dashboards
- Hierarchy: the one answer first (top-left), supporting numbers second, detail last. F-pattern reading puts top-left first [src Microsoft style guide on scanning, applies to layout].
- KPI tile = big number, label, delta vs previous period, tiny trend line. Max about 4 to 6 tiles. Say the period ("last 30 days").
- Show the unit and the date range on every chart. Pick one default range.
- Chart choice: line for change over time; bar for compare categories; stacked only when the total matters; avoid pie past 3 slices; table when exact numbers matter. Do not start a bar axis above zero.
- Color: use a small, fixed palette, never color alone for meaning (see [[color-perception-and-contrast]]).
- Refresh: show "updated 12:04" and refresh quietly; avoid layout jumps.
- Reference for restraint: Plausible's one-page dashboard (named in [[software-by-type]]; not re-fetched).

### Game stat overlays and trackers (item-tracker style)
- In-game overlay must not block play: small, corner-anchored, adjustable opacity and size, click-through, hotkey to hide.
- Show what changes decisions (items, stacks, rates) big; put totals and history in a separate full window.
- Sort by what the player needs right now (most recent first, or highest value) and highlight new entries briefly, then settle (motion budget in [[motion-and-timing]]).
- Numbers: abbreviate large values (1.2K, 3.4M) but show exact on hover. Use icons plus short text, not icons alone.
- See [[game-menus-and-hud]] for HUD placement and [[motion-attention-and-visual-limits]] for peripheral vision limits.

## Gotchas
- Right-aligned numbers with variable-width digits.
- A dashboard of 20 equal-weight tiles; nothing is the answer.
- Truncating names in a narrow column with no tooltip.
- Auto-refresh that resets the scroll or the sort.
- Pie charts of 8 slices; gradients on bars.
- Hover-only row actions (invisible on touch and keyboard).

## Related
- [[software-by-type]] — dashboard and tracker layouts
- [[gestalt-and-visual-hierarchy]] — grouping, hierarchy
- [[color-perception-and-contrast]] — status colors and colorblind-safe palettes
- [[scenarios-and-states]] — empty, loading, error states
- [[responsiveness-and-latency]] — keeping big lists fast
- [[game-menus-and-hud]] — overlay placement

## Sources
- https://www.nngroup.com/articles/data-tables/ — sticky headers, sorting, row and batch actions (alignment and density were not on the page), checked 2026-12-03
- https://learn.microsoft.com/en-us/style-guide/scannable-content/ — first-screen and upper-left emphasis, checked 2026-12-03
- Alignment, density and chart rules are common practice, not re-sourced here
