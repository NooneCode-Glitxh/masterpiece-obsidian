---
description: 'One-screen review checklist for spacing, alignment, type hierarchy, contrast, clipped text and the common amateur mistakes, each with its fix. Run on any UI before calling it done or when judging a screenshot.'
tags: [ui-ux, layout, typography, checklist, review]
updated: 2026-12-03
---
# Spacing and Type Checklist

Run this on every screen (screenshot at 100%, then at the other scale/viewport). Details and numbers: [[lt-spacing-systems]], [[lt-alignment-and-grids]], [[lt-type-scale-and-sizes]], [[lt-line-height-length-and-tracking]]. All items **[rule]** unless a link gives the source.

## Recommendations
- Judge by looking at the real build ([[feel-vocabulary]]): screenshot the exact build, then run the list. One representative check per shared component, not every control.
- Fix the class of error (token, shared style), not the single instance.

## How-to / examples

### The pass (do in this order)
1. **Squint test.** Blur the screenshot or squint: do you see 3-5 clear groups, one focal point, one obvious primary action? If it looks like one grey mass or ten equal blocks, fix hierarchy first.
2. **Spacing tokens.** Every gap is on the ladder 4-8-12-16-24-32-48-64-96. Measure 5 gaps with a ruler overlay; any value off the ladder is a bug.
3. **Inside < outside.** Gap inside each group is clearly smaller than the gap between groups (>= 1.5x).
4. **Alignment.** Shared left edge for stacked blocks; baselines match in rows; icons centered on the first text line; right edges of numeric columns line up; nothing off by 1-3 px next to a divider.
5. **Type hierarchy.** 3-4 sizes max on the screen; each step visibly different (>= 1.125x or a weight change of 200+); one H1; secondary text in a lighter color, not a smaller size alone.
6. **Readability.** Body >= 16 px web / 14 desktop; no text under 12 px (11 only for tiny labels); line length 45-75 characters; line-height 1.4-1.6 body.
7. **Contrast.** 4.5:1 normal text, 3:1 large text and UI parts; check text over images and disabled states ([[color-perception-and-contrast]]).
8. **Clipping and overflow.** Longest realistic string, double-length (German), 200% text size: no clipped text, no horizontal scroll, ellipsis where needed, tooltips for truncated.
9. **Hit areas.** 44 px touch / 24 px minimum desktop; neighbours >= 8 apart ([[mobile-web-patterns]]).
10. **States.** Hover, pressed, focus ring, disabled, empty, loading, error each have the same spacing as the rest ([[scenarios-and-states]]).
11. **Platform fit.** Windows: multiples of 4 epx, Segoe UI Variable or a deliberate brand font ([[software-by-type]]). Safe area on TV/phone ([[lt-page-and-screen-layouts]]).
12. **Identity.** Does it look like THIS product, not a default template ([[distinctive-design]])?

### Amateur tells and fixes
| Tell | Why it reads amateur | Fix |
|---|---|---|
| Text touching a container edge | no padding | 12-16 min padding; match all four sides |
| Mixed random gaps (10, 14, 18, 22) | no system | snap to the ladder, set tokens |
| Everything the same size and weight | no hierarchy | pick one hero, make it 1.5-2x; mute the rest |
| Too many font sizes (6+) | noisy | cut to 4; reuse steps |
| 2-3 different fonts that are similar | looks like a mistake | one family, vary weight, or a real contrast pair ([[lt-choosing-fonts]]) |
| Center-aligned paragraphs | ragged both sides | left-align; center only 1-2 lines |
| Lines 100+ characters wide | tracking lost at line end | `max-width: 65ch` |
| Tight line-height on body (1.1-1.2) | lines collide | 1.5 |
| Loose line-height on a big heading (1.5) | headline falls apart | 1.05-1.2 |
| All-caps labels without tracking | cramped | +8% letter-spacing |
| Tiny grey text on grey | low contrast | darken to 4.5:1, raise size to 13-14 |
| Pure black on pure white, or pure white text on pure black | harsh, vibrates | #111-#1a1a1a on #fafafa; #e8e8e8 on #121212 |
| Icons different sizes/stroke | mixed packs | one pack, one stroke, 16/20/24 only ([[icon-systems]]) |
| Icon not centered with its text | box-centered not baseline | align to first line; 1 px optical nudge |
| Unequal card heights/contents | ragged grid | grid rows, subgrid, equal min-heights |
| Numbers jitter as they change | proportional digits | `tabular-nums`, reserve width |
| Numbers left-aligned in a table | hard to compare | right-align, same decimals |
| Border on everything | boxes everywhere | use spacing/background to group, 1 px only where needed |
| Different radius per component | inconsistent | 1 radius token per level (4/8/12) |
| Shadows heavy and dark | dated | two-layer soft shadow, 8-24% opacity |
| Buttons with different heights in one row | misaligned | same height token |
| Placeholder as label | disappears | visible label above ([[mobile-web-patterns]]) |
| Edge-to-edge content on wide screens | eye travel | container 1120-1280, prose 65ch |
| Hero text overlapping a busy photo | contrast fails | scrim, solid panel or move text |
| Orphan word on last line | looks sloppy | `text-wrap: balance` on headings |
| Different spacing above vs below sections | looks like an error | symmetric section padding |
| Crowded top bar | too many items | 3-5 items, rest in a menu |
| Text over 120% zoom breaks | fixed heights | min-height + padding, not fixed height |

### Quick numeric sanity table
| Check | Pass |
|---|---|
| Spacing values on screen | all in {4,8,12,16,24,32,48,64,96} |
| Distinct font sizes | <= 4 |
| Distinct weights | <= 3 |
| Font families | <= 2 (+1 mono) |
| Body size | 16 web / 14 desktop / 17 iOS / 18+ PC game / 26 TV |
| Line length | 45-75 characters |
| Body line-height | 1.4-1.6 |
| Contrast text / large / UI | 4.5 / 3 / 3 |
| Touch target | 44 px (48 Android) |
| Radii per screen | <= 3 distinct |

### Screenshot recipe (web)
```js
// paste in console: overlays any element whose margin/padding/gap is off the 4px grid
const bad=[];document.querySelectorAll('*').forEach(e=>{const s=getComputedStyle(e);
 ['paddingTop','paddingRight','paddingBottom','paddingLeft','marginTop','marginBottom','rowGap','columnGap'].forEach(p=>{
  const v=parseFloat(s[p]); if(v&&v%4) bad.push([e.tagName+'.'+e.className,p,v]);});});
console.table(bad.slice(0,40));
```
List of distinct font sizes: `[...new Set([...document.querySelectorAll('*')].map(e=>getComputedStyle(e).fontSize))]`.
For WPF/XAML: grep `Margin="` and `Padding="` for values not divisible by 4; grep `FontSize="` for distinct values.

## Gotchas
- Percent and viewport units produce fractional pixels; the grid check will flag them: ignore if intentional (fluid type, columns).
- A passing checklist does not equal good design. If it is generic, send it back for identity, not more spacing.
- Do not fix hierarchy by making everything bold.

## Related
- [[lt-spacing-systems]] — the ladder and relationship gaps
- [[lt-alignment-and-grids]] — alignment rules and optical fixes
- [[lt-type-scale-and-sizes]] — sizes and minimums
- [[lt-line-height-length-and-tracking]] — text detail rules
- [[lt-component-spacing-specs]] — control dimensions
- [[gestalt-and-visual-hierarchy]] — why the squint test works
- [[polish-and-quality-bar]] — how much polish is worth it

## Sources
- Derived from the other lt- notes; numbers sourced there (Microsoft Learn, Material 3 tokens, Primer, Atlassian, Butterick, WCAG 1.4.12).
- https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html (text must survive spacing overrides)
