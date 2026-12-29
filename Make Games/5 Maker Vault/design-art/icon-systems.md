---
description: 'Concrete icon grid, stroke, corner, spacing and consistency rules (Lucide guide) plus consistency checks. Read before designing or auditing any icon pack or UI icon.'
tags: [design-art]
updated: 2026-12-03
---
# Icon systems

## Recommendations
- One grid, one stroke width, one cap/join style across a whole set; never mix.
- No text, emoji, 3D, gradients or shadows inside system icons. A common set: 24 px grid, 2 px stroke, round caps.
- Brand/app icons and logos are not "system icons": they follow [[logo-and-brand-process]] and need real art ([[real-art-routes]]).

## How-to / examples
Lucide icon design guide, rule by rule:
- Canvas 24x24 only; keep >= 1 px padding to the edge.
- Stroke 2 px, centered on the path (no inside/outside), round joins, round caps on open paths.
- Corners: round nearly all; 90 deg corners on shapes >= 8 px get 2 px radius, < 8 px get 1 px; diagonals meeting at a right angle need ~2.41 px (1+sqrt2) to stay on grid; keep corners sharp where 3+ lines meet.
- Spacing: >= 2 px between distinct elements; inner gaps must fit a 2 px circle.
- Curves: simple arcs/quadratics; align Bezier handles; no extra control points.
- Align coordinates and diagonals to the pixel grid (off-grid diagonals blur); go off-grid only for a clear visual reason.
- Density: blur the icon at target size; dark heavy blobs mean too much detail.
- Centering: symmetric icons geometrically centered; asymmetric ones nudged optically.
- Reuse base geometry exactly across related icons; keep add-ons (badges, plus, slash) the same size and position everywhere.
- Consistency check: place next to the `circle` and `square` reference icons, side by side and stacked, plain and blurred; weight and centering must match.
- Rule conflicts: clarity > balance > consistency with the set.

## Gotchas
- No Material or Apple keyline/app-icon numbers are recorded here; for Apple app icons read developer.apple.com/design/human-interface-guidelines/app-icons directly.
- The Lucide numbers are Lucide's own convention; a thinner 1.5 px stroke at 16/20 px sizes is an extension some sets add, not part of Lucide.

## Related
- [[style-catalog]] — icon style must match the UI style chosen
- [[reference-libraries]] — icon sets to reference
- [[design-art-resources]] — free icon libraries and tools
- [[lt-component-spacing-specs]] — icon sizes inside buttons, rows and inputs

## Sources
- https://lucide.dev/guide/design/icon-design-guide (read)
