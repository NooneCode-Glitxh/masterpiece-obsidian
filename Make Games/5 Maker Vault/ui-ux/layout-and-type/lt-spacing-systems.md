---
description: 'Spacing numbers: 4/8 px base units, the token ladder 4-8-12-16-24-32-48-64-96, inside-smaller-than-outside proximity rule, gaps by relationship, density modes (compact, comfortable, spacious) and whitespace per surface type. Read before laying out or judging any UI.'
tags: [ui-ux, layout, typography, spacing]
updated: 2026-12-03
---
# Spacing Systems

How much space goes between things. Tags: **[src]** read from the named source this session, **[rule]** Claude's judgment, not sourced, **[unverified]** from memory, not re-read.

## Recommendations
- Rule: 8 px grid, tokens in one place, no ad-hoc pixel values in components. Odd values (5, 7, 15, 18) mean someone eyeballed it.
- Every gap in a screen comes from the ladder below. If a value is not on the ladder, the layout is wrong or the ladder needs a deliberate new step.
- Proximity first: space inside a group is smaller than space between groups. See [[gestalt-and-visual-hierarchy]] for why.
- UI strings ASCII-only, no emoji in UI.

## How-to / examples

### Base unit: 4 or 8
- **4 px base, 8 px steps in practice.** Windows: sizes, margins and positions in multiples of 4 epx because Windows scale plateaus (125%, 150%, 175%...) turn 4 into whole pixels (4 x 125% = 5), keeping edges crisp. Text is exempt **[src: Microsoft Learn, screen sizes and breakpoints]**.
- Fluent 2 ramp (base 4): 0, 2, 4, 6, 8, 10, 12, 16, 20, 24, 28, 32, 36, 40, 48, 52, 56. The 2/6/10 steps exist only to pad icons onto the 4 grid **[src: Fluent 2 layout]**.
- Atlassian (base 8): 2, 4, 6, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80 **[src: atlassian.design spacing]**.
- GitHub Primer: 2, 4, 6, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 64, 80, 96, 112, 128 **[src: primer.style size]**.
- Pick 8 as the step for layout (gaps, section padding) and 4 for fine work (icon-to-text, badge padding). Do not mix a 5 or 10 base in one product.

### The ladder (use this unless a product defines its own)
| Token | px | Typical use |
|---|---|---|
| space-1 | 4 | icon to its label, badge padding, tight chip gaps |
| space-2 | 8 | between buttons, label to control (compact), list row inner gap |
| space-3 | 12 | control to label, between related fields, small card padding |
| space-4 | 16 | standard padding, gap between fields, surface edge to text |
| space-5 | 24 | card padding, gap between groups |
| space-6 | 32 | between sections inside a page, dialog padding |
| space-7 | 48 | page section gap (mobile), hero inner gaps |
| space-8 | 64 | page section padding (tablet) |
| space-9 | 96 | page section padding (desktop), hero |
Tailwind multiplies a 0.25rem unit (class `p-4` = 16 px) **[unverified: not re-read]**, which is the same 4 px base.

### Windows content spacing (exact)
| Between | Gap |
|---|---|
| two buttons | 8 epx |
| button and flyout | 8 epx |
| control and its header | 8 epx |
| control and its label | 12 epx |
| two content areas | 12 epx |
| surface edge and its text | 16 epx |
**[src: Microsoft Learn, content-basics]**. Title + subtitle + body stack uses 12 epx between blocks; in a confined space use Body Strong for the title with no extra gap.

### Proximity rule (inside < outside)
- [rule] Gap between groups >= 1.5x to 2x the gap inside a group. Fields in a form: 8-12 inside a field (label to input), 16-24 between fields, 32-48 between sections.
- Quick test: squint. If you cannot tell which label belongs to which input, the inside gap is too big or the outside gap too small.
- Padding of a container >= the biggest gap inside it, or the contents look like they are escaping. Card padding 16-24 with 8-12 gaps inside is the usual shape.
- Nested containers: the inner container's padding is smaller than the outer's (24 outside, 16 inside) or equal; never bigger.

### Spacing by relationship
| Relationship | Gap | Example |
|---|---|---|
| Same element, parts | 2-4 | icon and text in a button (Primer gap 4 for small, 8 for medium) |
| Same group | 8 | stacked list rows, radio options |
| Related groups | 16 | field and next field |
| Different groups | 24-32 | form block and next block |
| Different sections | 48-96 | page sections |
| Page edge | 16 phone, 24 tablet, 32-48 desktop [rule] | gutters |

### Density modes
Primer ships three: condensed, normal, spacious. Stack gap/padding 8 / 16 / 24; control inline padding 8 / 12 / 16 (small to xlarge controls) **[src: primer.style size]**. Control heights: 24, 28, 32, 40, 48 (xsmall to xlarge).
| Mode | Row/control height | Gaps | Use |
|---|---|---|---|
| Compact | 24-32 | 4-8 | pro tools, tables, DAW/plugin panels, dev tools (see [[software-by-type]]) |
| Comfortable | 36-40 | 8-16 | default desktop apps, settings, dashboards |
| Spacious | 44-56 | 16-24 | touch, TV/console menus, marketing pages, onboarding |
[rule] Ship one density as the default and offer a second only if power users need it. Touch always gets spacious (44-48 hit area, see [[mobile-web-patterns]]).

### Whitespace per surface
| Surface | Edge margin | Between sections | Notes [rule] |
|---|---|---|---|
| Marketing site | 16 phone, 24-48 desktop | 64 phone to 96-128 desktop | generous; one idea per screen |
| Web app / dashboard | 16-24 | 24-32 | dense, aligned, 1 px lines carry grouping |
| Desktop app | 12-24 (Windows NavigationView content: 12 minimal, 24 otherwise **[src]**) | 16-24 | fixed chrome, tight |
| Dialog | 24 | 16 | 24 outer, 8 between buttons |
| Game menu (TV) | 5-10% safe zone, then 32-64 | 24-48 | big gaps because focus scale grows items |
| Plugin panel | 8-16 | 8-16 | everything on 8 grid, see [[lt-page-and-screen-layouts]] |

### Tokens in code
```css
:root {
  --space-1: 4px;  --space-2: 8px;  --space-3: 12px; --space-4: 16px;
  --space-5: 24px; --space-6: 32px; --space-7: 48px; --space-8: 64px; --space-9: 96px;
}
.stack > * + * { margin-block-start: var(--stack-gap, var(--space-4)); } /* owl: gap lives in the parent */
.card { padding: var(--space-5); display: grid; gap: var(--space-3); }
```
```xml
<!-- WPF / WinUI: one dictionary, multiples of 4 -->
<sys:Double x:Key="Space2">8</sys:Double>
<Thickness x:Key="CardPadding">16</Thickness>
<Style TargetType="StackPanel" x:Key="FieldStack"><Setter Property="Spacing" Value="8"/></Style>
```
```lua
-- Roblox: offsets for gaps, scale for layout; one padding helper
local function pad(frame, px) local p = Instance.new("UIPadding"); for _,s in {"PaddingTop","PaddingBottom","PaddingLeft","PaddingRight"} do p[s] = UDim.new(0, px) end; p.Parent = frame end
```

### Five quick spacing rules (TikTok lesson, 2026-12-03)
- **One scale:** every gap from 4, 8, 16, 24, 32, 48. A 13 or 15 reads as cheap even when nobody can say why.
- **Space groups things:** 8 px label to its field, 32 px between sections; the groups show with no divider lines.
- **Three values per screen:** tight 8, default 16, section 32. Each extra invented gap looks like a mistake.
- **Padding follows the type:** a 16 px label gets 8-12 px padding; a 48 px title gets about 32 px of air.
- **Check with an 8 px grid overlay:** every edge should land on a line (browser: a repeating-linear-gradient overlay or the DevTools grid).

## Gotchas
- Margin plus padding plus gap stacked from three nested components = double spacing. Own the gap in one place (the parent layout).
- Vertical margins collapse in normal flow but not in flex/grid; do not mix.
- 1 px borders count toward size unless `box-sizing: border-box`.
- Spacing that scales by viewport (`vw`) breaks the grid; use steps per breakpoint.
- WPF `Margin="5"` and `Padding="10,3"` in old code: replace with ladder values, do not "fix" one at a time.
- Equal gaps do not look equal when one neighbour is a light-weight icon; nudge optically (see [[lt-alignment-and-grids]]).

## Related
- [[lt-alignment-and-grids]] — what lines up with what
- [[lt-component-spacing-specs]] — the numbers for buttons, inputs, cards
- [[lt-spacing-and-type-checklist]] — review pass
- [[gestalt-and-visual-hierarchy]] — proximity and grouping
- [[software-by-type]] — Windows 4 epx rule and density per app type
- [[feel-vocabulary]] — "cramped", "airy", "premium" mapped to moves

## Sources
- https://learn.microsoft.com/en-us/windows/apps/design/basics/content-basics (8/12/16 epx gaps)
- https://learn.microsoft.com/en-us/windows/apps/design/layout/screen-sizes-and-breakpoints-for-responsive-design (multiples of 4)
- https://fluent2.microsoft.design/layout (spacing ramp, base 4)
- https://atlassian.design/foundations/spacing (tokens, small/medium/large use)
- https://primer.style/foundations/primitives/size (scale, control heights, density padding)
- TikTok by designmotionhq, "Your spacing looks cheap", auto-captions read 2026-12-03 (it promotes the paid UX Engine plugin; not bought).
