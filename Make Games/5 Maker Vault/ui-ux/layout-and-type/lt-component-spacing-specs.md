---
description: 'Component dimensions from real design systems: button heights and padding, inputs and labels, cards, list and table rows, dialogs, menus, tabs, nav and sidebars, tooltips, toasts, badges, switches, icon vs text sizes. Each number says which system it comes from. Read when sizing any control.'
tags: [ui-ux, layout, typography, components]
updated: 2026-12-03
---
# Component Spacing Specs

Source tags per number: **[M3]** Material 3 token source (material-web v0_192, read), **[Primer]** primer.style size (read), **[Win]** Microsoft Learn (read), **[Fluent]** fluent2.microsoft.design (read), **[Atl]** Atlassian (read), **[HIG]** Apple (read), **[rule]** Claude's judgment, **[unverified]** from memory. Radix/shadcn pages were not fetched this session.

## Recommendations
- Pick ONE system's proportions per product and stick to it; do not mix M3 heights with Primer padding.
- Every control keeps a 44 x 44 (touch) or 24 x 24 (WCAG minimum) hit area even if the visuals are smaller ([[mobile-web-patterns]]).
- Sizes on the ladder in [[lt-spacing-systems]]; type from [[lt-type-scale-and-sizes]].

## How-to / examples

### Buttons
| System | Heights | Padding / gaps | Text | Radius |
|---|---|---|---|---|
| Primer | 24 (xs), 28 (sm), 32 (md), 40 (lg), 48 (xl) | inline 8/12/16 by density; gap icon-text 4 (xs, sm), 8 (md+); block padding 2, 4, 6, 10, 14 | | 6 default, 3 small, 12 large |
| M3 | 40 | label-large 14/20 weight 500 tracking 0.1; icon inside button 18 | 14 | full (pill) |
| Win/Fluent | 32 default [unverified: from memory, XAML MinHeight 32], 8 epx between neighbours **[Win]** | | Body 14/20 | 4 controls / 8 overlays [unverified] |
| Apple | 44 touch minimum **[Fluent iOS/web 44, Android 48]** | | Body 17 | |
| shadcn | h-8 / h-9 / h-10 = 32 / 36 / 40 **[unverified]** | px-3 / px-4 / px-6 | 14 | 6-8 |
[rule] Default web/app button: 36-40 high, 16 horizontal padding, 8 icon gap, label 14-16 at weight 500-600, one filled primary per view, secondary outline, tertiary text. Min width 64-88. Icon-only: square, same height.

### Inputs and labels
- M3: outlined/filled text field leading icon 24; input text body-large 16/24, label body-large, populated label body-small 12/16, supporting text 12/16 **[M3]**. Field height 56 **[unverified]**.
- Primer: text input uses the same control heights (32 md, 40 lg).
- Windows: control to header 8, control to label 12 epx **[Win]**.
- [rule] Single field: label (14, weight 500) above, 8 gap, input 36-40 high with 12 horizontal padding, helper/error text 12-13 below at 4-6 gap. 16-24 between fields. Placeholder is not a label ([[mobile-web-patterns]]). Input text 16 px on phone.
- Checkbox: icon 18 within a 40 state layer **[M3]**; hit area 40-44. Switch: track 52 x 32, handle 24 selected, state layer 40 **[M3]**. Radio: 20 [rule].

### Cards
- Primer: stack padding 16 normal, 24 spacious, 8 condensed; radius 6 or 12 **[Primer]**.
- Windows: 12 epx between cards/content areas **[Win]**; 8 inside groups.
- Atlassian: "vertical spacing in cards" medium range (12-24); gaps inside cards small (0-8) **[Atl]**.
- [rule] Card padding 16 (compact) / 20-24 (comfortable); title 16-18 semibold, meta 12-14; image on top full-bleed, radius matches outer minus border; gap between cards 16-24 (12 in dense dashboards); actions bottom with 8-12 gap.

### List rows
- Windows multi-line list: Body + Caption text with 32 epx icons; Body Strong for section headers **[Win]**. Large-graphic list: Body, left-aligned to image.
- Row height [rule]: dense 28-32 (pro tools, logs), standard 40-48 (apps), touch 56+ with two lines (M3 list one-line ~56, two-line ~72 **[unverified]**).
- Horizontal padding 12-16; icon 20-24 with 12-16 gap to text; trailing action right-aligned 12-16 from edge; divider 1 px at 8-12% opacity, inset to the text edge.
- Selected row: clear fill, 2-3 px accent bar optional; hover a lighter fill; focus ring 2 px.

### Table rows
- [rule] Header 32-40 (caption/label 12-13 uppercase or 600); body rows 32 dense / 40 default / 48 comfortable; cell padding 8-12 horizontal, text 13-14; numeric right-aligned with tabular numerals; sticky header; zebra OR 1 px lines, not both. Atlassian lists "padding for table cells" in the small range (0-8) **[Atl]**.

### Dialogs and menus
- Dialog: padding 24, title 20-24 semibold, 16 between title and body, 24 above buttons, 8 between buttons; width 320-560, max 90% of window **[rule]**. Primer overlay widths 192 (xs), 320, 480, 640, 960; heights 256, 320, 432, 600; overlay padding 16 (8 condensed), offset 4, radius 6 **[Primer]**. M3 dialog uses headline-small (24/32), body-medium (14/20), label-large buttons, extra-large corners **[M3]**.
- Dialog buttons: Windows puts affirmative leftmost and the safe close rightmost; at least one safe button; one dialog per window **[Win dialogs]**.
- Menu: item height 32-36 desktop (40 touch), padding 12 horizontal, icon 16-20 with 8-12 gap, separators 1 px with 4-8 margin, width 180-320, gap from trigger 4 **[Primer offset 4; Atl: gap trigger-menu small range]**.

### Tabs, nav bars, sidebars
- M3 primary tab: container 48 high (more with icon + label), active indicator 3 px, icon 24, label title-small 14/20 **[M3]**.
- Windows NavigationView: header area fixed 52 high; content margins 12 (minimal) or 24; pane modes: expanded >= 1008 epx, icon-only compact 641-1007, menu button only <= 640 **[Win]**. Pane widths 48 compact / 320 open **[unverified]**; item height 40 [unverified].
- Sidebar [rule]: 240-280 px expanded, 56-64 collapsed, item 36-40 high, 8 gap, section label 11-12 caps.
- Top bar [rule]: 56-64 web, 48 dense app, 32 Windows title bar ([[lt-page-and-screen-layouts]]).
- Bottom bar (mobile) 56-64 + safe-area ([[mobile-web-patterns]]); M3 nav bar 80 **[unverified]**.

### Tooltips, toasts, badges
- Tooltip [rule]: 12-13 px text, padding 6-8 x 10-12, max width 240-320, 4-8 from target, radius 4-6, delay 400-700 ms.
- Toast / snackbar [rule]: width 320-420 desktop, full width minus 16 margin on phone, padding 12-16, 8-12 gap to stack neighbours, 4-6 s (errors persist), bottom-right desktop, bottom-center phone ([[scenarios-and-states]]).
- Badge / chip [rule]: height 20-24 (small), padding 6-8 x 2-4, text 11-12 weight 500-600, radius pill; count badge min 16-18.
- Atlassian puts badge/icon-button padding in the small range (0-8) **[Atl]**.

### Icon size vs text size [rule]
| Text | Icon beside it | Gap |
|---|---|---|
| 12 | 14-16 | 4 |
| 14 | 16-20 | 4-8 |
| 16 | 20-24 | 8 |
| 20-24 | 24-32 | 8-12 |
Icons come in a fixed set (16, 20, 24, 32 are standard; 48 and up for illustrations). M3 uses 24 in buttons' parents (icon button, tabs, field icons) and 18 inside buttons **[M3]**; Windows window icon 16 with 16 margins **[Win]**. Stroke weight matches the text weight (see [[icon-systems]]).

### Window chrome (Windows)
Standard title bar 32 high, icon 16 x 16 at 16 from the edge, 16 gap icon to title, title in Caption style; 48 high if a search box or account picture is there; double-click toggles maximize **[Win title bar]**.

## Gotchas
- Copying M3 heights with Primer type sizes gives rows that feel too loose.
- Icon-only buttons with a 16 icon in a 24 box fail the 44 touch target unless the hit area is padded.
- Two tooltips or toasts stacked without a gap collide.
- Dialog widths in px overflow on phones; use `min(100% - 32px, 480px)`.

## Related
- [[lt-spacing-systems]] — token ladder these use
- [[lt-type-scale-and-sizes]] — text inside components
- [[lt-page-and-screen-layouts]] — how components sit on a page
- [[software-by-type]] — Windows chrome and Fluent notes
- [[scenarios-and-states]] — empty, loading, error states
- [[motion-and-timing]] — tooltip delays and press timing
- [[icon-systems]] — icon grid and stroke rules for icons inside components

## Sources
- https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/v0_192/_md-comp-filled-button.scss (and outlined-button, switch, checkbox, tabs, dialog, text-field token files)
- https://primer.style/foundations/primitives/size
- https://learn.microsoft.com/en-us/windows/apps/design/basics/content-basics
- https://learn.microsoft.com/en-us/windows/apps/design/basics/titlebar-design
- https://learn.microsoft.com/en-us/windows/apps/design/controls/dialogs-and-flyouts/dialogs
- https://learn.microsoft.com/en-us/windows/apps/design/controls/navigationview
- https://fluent2.microsoft.design/layout (touch 44 / 48)
- https://atlassian.design/foundations/spacing
- Not read: Radix Themes, shadcn/ui source, m3.material.io component pages (JS), Apple button pages.
