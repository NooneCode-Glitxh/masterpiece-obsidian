---
description: 'Mobile web rules: touch target sizes (WCAG 2.2 / Apple / Material / NN/g), thumb zones, sticky click-to-call, nav patterns, mobile forms, viewport and safe-area gotchas, mobile perf, hover-less design, test checklist. Read before building or reviewing any site on a phone.'
tags: [ui-ux]
updated: 2026-12-03
---
# Mobile Web Patterns

Pairs with [[websites-by-type]] (what each site type needs first-screen), [[responsiveness-and-latency]] (feel budgets), and the web-design note [[performance-and-a11y]].

## Recommendations
- Build phone-first. Sites are often judged on a phone screenshot; check 390 x 844 (iPhone-class) and 360 x 800 (Android-class) before desktop.
- Every tappable thing: 44 x 44 CSS px hit area minimum, 48 for primary actions. Visible icon may be smaller; pad the hit area instead.
- Gap between adjacent targets: 8 px minimum; 12+ on rows of icon buttons.
- One primary action per screen, in the bottom third. Local business: sticky click-to-call bar.
- Body text 16 px minimum (also stops iOS Safari zooming on input focus). Line length 35-45 characters on phone is fine.
- Nav: 4-5 visible items -> bottom bar or inline; more -> labelled "Menu" button, not an unlabelled icon alone.
- Hover is a bonus, never the only path. Every hover state needs a tap/focus equivalent.
- Use `100svh`, never plain `100vh`, for full-height heroes.
- Ship the LCP image with `fetchpriority="high"`, no lazy-load, correct `width`/`height`.

## How-to / examples

### Touch target sizes (the numbers)
| Source | Size | Status |
|---|---|---|
| WCAG 2.2 SC 2.5.8 Target Size (Minimum), AA | 24 x 24 CSS px; smaller is OK if a 24 px circle centred on it touches no other target | read from W3C |
| WCAG 2.5.5 Target Size (Enhanced), AAA | 44 x 44 CSS px | read from W3C |
| NN/g | 1 cm x 1 cm physical minimum; ~2 cm for primary or in-motion CTAs; ~2 mm gap "often-recommended" | read from NN/g |
| Apple HIG | 44 x 44 pt | (unverified; HIG page is JS-rendered) |
| Material / Android | 48 x 48 dp | read from Android accessibility docs |

WCAG 2.5.8 exceptions: spacing, inline-in-text links, equivalent control elsewhere, essential, user-agent-sized. So: 24 is the legal floor, 44-48 is the design target.

Enlarge the hit area without changing the look:
```css
.icon-btn { position: relative; width: 24px; height: 24px; }
.icon-btn::after { content: ""; position: absolute; inset: -10px; } /* 44px hit area */
```
Overlap check: padded hit areas of neighbours must not overlap, or the wrong thing fires.

### Thumb zones
- Hoober (via Smashing, secondhand): ~49% hold the phone one-handed with thumb doing the work; Josh Clark puts thumb-driven use at ~75%. Treat as directional, not exact.
- Reachable: bottom-centre and the lower half. Hard: top corners, especially opposite the holding hand. On big phones the top bar is a stretch.
- Rule: frequent/primary actions low (bottom bar, sticky CTA, bottom sheet); rare/destructive actions high or behind a confirm. Close/back at top is fine because it is infrequent.
- Smashing author's swipe data: swipes start at the edge and go diagonally down toward the middle; she recommends swipe areas at least 45 px tall and wide.
- Browser chrome (URL bar, tab bar on iOS Safari) already eats the bottom ~80-100 px; leave a gap so your bottom bar does not collide (see safe-area below).

### Sticky CTA / click-to-call (local business)
- Bar pinned bottom: [Call] [Get directions] or [Book]. Height 56-64 px + safe-area padding. One filled button, one outlined.
- Call button is `<a href="tel:+15205550123">` (E.164, no spaces). Directions: `https://www.google.com/maps/dir/?api=1&destination=...` or the maps link the business uses.
- Show only on mobile (`@media (max-width: 767px)` or `(pointer: coarse)`); hide on desktop where the header phone number carries it.
- Reserve space: `body { padding-bottom: calc(64px + env(safe-area-inset-bottom)); }` so the footer is not covered.
- Hide the bar while the keyboard is open or when a form is focused (it floats over inputs on some browsers).
- Do not stack a cookie banner, chat bubble and sticky bar at the bottom. Pick one persistent bottom element.
- Track taps as the conversion event (call tap = lead).

### Mobile navigation patterns (NN/g, with fit notes)
| Pattern | Fits | Cost |
|---|---|---|
| Top bar, inline links | 3-4 short items | Beyond ~5 options does not fit with decent targets |
| Bottom tab bar | App-like site/PWA/web app, 4-5 always-visible destinations | Persistent so it eats screen height; hidden/carousel tabs get missed |
| Hamburger / "Menu" | Many pages, content-first (blog, portfolio, brochure site) | Least discoverable; label with the word "Menu" where room allows |
| Navigation hub (home lists everything) | Task-based, one branch per visit (check-in, settings) | Every move returns to the hub |
| Full-screen overlay menu | Portfolio / brand sites wanting drama | Must trap focus, close on Esc and link tap, lock body scroll |
| Gesture-only (edge swipe) | Never alone | NN/g: even less discoverable; conflicts with iOS Back swipe |

Menu details: tap target on each link 48 px tall; current page marked; close button in same spot as open button; ESC and backdrop close; `aria-expanded` on the toggle.
Single-page local-business sites: skip the menu, use 4 anchor links in a horizontal scroller or just the sticky CTA.

### Forms on mobile (web.dev + MDN)
- One column. Visible `<label>` per field (not placeholder-as-label). Label above the field.
- Right type per field: `type="email"`, `type="tel"`, `type="url"`. For digits that are not quantities (PIN, card, ZIP) use `type="text" inputmode="numeric"`, not `type="number"` (adds spinners; mangles leading zeros).
- `inputmode` values: `numeric` (0-9), `decimal`, `tel` (keypad with * #), `email`, `url`, `search`, `none`. It only changes the keyboard; it does not validate.
- `autocomplete` on everything that has a token: `name`, `email`, `tel`, `street-address` (or `address-line1/2`), `postal-code`, `cc-number`, `cc-exp`, `cc-csc`, `one-time-code` (SMS code autofill), `current-password` / `new-password`, `username`. Prefix `shipping` / `billing` when both exist.
- One full-name field (`autocomplete="name"`) beats first+last+title. Stable `name`/`id` values or autofill breaks.
- `enterkeyhint="next"` on middle fields, `"done"`/`"go"`/`"search"` on the last, so the return key says the right thing.
- Validate while typing/on blur, not only on submit. Disable submit only to stop double-submits after a tap, not because the form is incomplete; say what to fix instead.
- Font size 16 px minimum on inputs (iOS Safari zooms smaller ones on focus).
- Avoid custom dropdowns and split date selects; native `<select>` and `<input type="date">` give the OS picker and keep autofill.
- Contact forms for local businesses: name, phone, short message. Three fields beats seven.

### Viewport and safe-area
```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
```
- Do not set `user-scalable=no` or `maximum-scale=1`: blocks pinch-zoom, an accessibility failure.
- `env(safe-area-inset-top|right|bottom|left)` is 0 unless the page opts in with `viewport-fit=cover` (MDN page itself did not state this; it is standard iOS behaviour, test on a real iPhone). Use with fallback: `padding-bottom: calc(12px + env(safe-area-inset-bottom, 0px))`.
- Viewport units (web.dev): `lvh` = toolbars retracted (largest, can overflow visible area while toolbars show), `svh` = toolbars expanded (smallest, always fits), `dvh` = tracks the toolbars. Support: Safari 15.4, Firefox 101, Chrome 108.
  - Hero that must be fully visible on load: `min-height: 100svh`.
  - Full-height app shell/overlay: `100dvh` (note: updates are throttled and can jump while scrolling).
  - Provide a fallback line first: `height: 100vh; height: 100dvh;`.
- The on-screen keyboard does NOT change these units by default. Fixed bottom elements stay behind/over the keyboard; use `visualViewport` API if a bottom-pinned input must ride above it.
- `overscroll-behavior: contain` on modals/drawers stops scroll chaining to the page behind; on the root it stops pull-to-refresh (MDN notes limited Baseline support, treat as progressive enhancement).
- `touch-action: manipulation` on buttons/links removes double-tap-zoom click delay while keeping pan and pinch (MDN). Never `touch-action: none` on content (blocks zoom); only on canvas/map/game surfaces that handle gestures themselves.
- Horizontal overflow: any element wider than the viewport makes the whole page pan sideways. Find it: `document.querySelectorAll('*')` where `getBoundingClientRect().right > innerWidth`.
- `position: sticky` breaks if an ancestor has `overflow: hidden/auto`.

### Mobile performance
Targets (web.dev): LCP <= 2.5 s, INP <= 200 ms, both at p75 for real mobile users. Test on throttled "Slow 4G / 4x CPU", not the dev machine.
- LCP image: in the HTML (not JS-injected, not CSS background), `fetchpriority="high"` on one or two images only, never `loading="lazy"` on it.
- Below-fold images: `loading="lazy"` + `decoding="async"` + explicit `width`/`height` (or `aspect-ratio`) to stop layout shift.
- `srcset`/`sizes` so phones get ~800 px wide, not 2400. Prefer AVIF/WebP with JPEG fallback.
- Fonts (web.dev): WOFF2 only; subset; `font-display: swap` for brand display type, `optional` for body to avoid shifts; add `size-adjust` on the fallback to cut CLS; preload only the one or two critical files (preload ignores `unicode-range`). Replace icon fonts with SVG.
- 2 font families, 2-3 weights max on a phone.
- JS: split by route, defer non-critical, keep click handlers tiny and defer extra work (INP). Long tasks on load are what make first taps feel dead.
- Three.js or video heroes on a phone: ship a static poster as the LCP, start the canvas after load/idle, drop pixel ratio to ~1.5-2 max, pause when tab hidden or off-screen, and honour `prefers-reduced-motion`. Full rules in [[performance-and-a11y]].
- Autoplay video only muted, inline (`playsinline`), small file; no autoplay on data-saver.

### Hover-less interaction design
- Detect capability, not device: `@media (hover: hover) and (pointer: fine) { .card:hover {...} }`. MDN: `hover: none` is also reported by phones that emulate hover on long-press.
- Anything revealed on hover (menus, tooltips, extra card info) must also open on tap/focus, or be visible by default on touch.
- No tooltips as the only label; put the label in text or `aria-label` + visible text near it.
- Press feedback replaces hover: `:active` state (scale 0.97 or darker fill) appears within one frame (~16 ms); see [[responsiveness-and-latency]].
- Avoid hover-intent menus and cursor-follow effects on touch; replace with scroll-linked or tap-triggered equivalents.
- Long-press and swipe-to-reveal are invisible: always offer a visible button path too (Android a11y guidance: expose gesture-only actions as an alternative action).
- `-webkit-tap-highlight-color`: restyle rather than `transparent` unless you supply your own pressed state.

## Gotchas
- Plain `100vh` on iOS Safari overflows the visible area when the URL bar is showing: the bottom CTA sits off-screen. Use `svh`/`dvh`.
- Sticky bottom bar without safe-area padding sits on the iPhone home indicator.
- `type="number"` for phone/ZIP/card fields: spinners, lost leading zeros, wrong keypad.
- Input font under 16 px triggers iOS zoom-on-focus and the page stays zoomed.
- Disabling zoom "to look like an app" fails accessibility (see [[performance-and-a11y]]).
- Fixed elements inside a transformed parent stop being fixed (transform creates a containing block).
- Hamburger with no label on a business site: older visitors miss it; they then leave. Label it or show the 3-4 essentials inline.
- Hero text over a photo: phone crops differ; check contrast with the crop actually shown at 390 px.
- Hover-only dropdown on a mobile menu = unreachable submenus.
- Testing only in desktop devtools: it does not reproduce the retracting URL bar, safe-area, keyboard resize or real touch precision.
- Cookie banner + sticky bar + chat widget all bottom-fixed: three layers covering 40% of a phone.

## Testing checklist
1. Real device or Chrome devtools device mode at 360 x 800, 390 x 844, 430 x 932, plus 768 x 1024 tablet. Landscape once.
2. First screen (no scroll, URL bar visible) shows the primary CTA and the one-line "what is this" ([[websites-by-type]]).
3. No horizontal scroll at any width.
4. Every tappable element >= 44 px hit area; neighbours not overlapping (run devtools overlay or Lighthouse tap-target audit).
5. Sticky bar: not covering the footer, form fields or last content; safe-area padding present; `tel:` link dials.
6. Forms: each field brings the right keyboard; autofill fills name/email/phone/address; return key label right; no zoom on focus.
7. Menu: opens, closes (button, backdrop, Esc, link tap), body scroll locked while open, focus returns to toggle.
8. Throttled run (Slow 4G, 4x CPU): hero visible fast, no layout jump when fonts/images land, first tap responds < 200 ms.
9. Hover-only content reachable by tap; keyboard Tab order sane.
10. `prefers-reduced-motion: reduce` turns off parallax, autoplay and big transforms.
11. Pinch-zoom works; text still readable at 200% zoom.
12. Screenshot the phone view for the review (judge by seeing it).

## Related
- [[ui-and-feel]] — Roblox thumb zones and touch scaling
- [[motion-and-timing]] — hover-less press feedback timing
- [[lt-type-scale-and-sizes]] — font sizes per role on phone, clamp() fluid type

## Sources
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html (24 px, exceptions)
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html (2.5.5, 44 px, AAA)
- https://developer.android.com/guide/topics/ui/accessibility/apps (48 x 48 dp)
- https://www.nngroup.com/articles/touch-target-size/ (1 cm, 2 cm, ~2 mm gap)
- https://www.nngroup.com/articles/mobile-navigation-patterns/ (nav patterns, 4-5 items)
- https://www.smashingmagazine.com/2016/09/the-thumb-zone-designing-for-mobile-users/ (49%, 75%, 45 px swipe; secondhand figures)
- https://web.dev/blog/viewport-units (svh/lvh/dvh, support versions, throttling, keyboard)
- https://developer.mozilla.org/en-US/docs/Web/CSS/env (safe-area-inset, fallback syntax)
- https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/autocomplete (tokens)
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inputmode (inputmode values)
- https://web.dev/articles/payment-and-address-form-best-practices (form rules, enterkeyhint)
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/hover (hover feature)
- https://developer.mozilla.org/en-US/docs/Web/CSS/touch-action (manipulation)
- https://developer.mozilla.org/en-US/docs/Web/CSS/overscroll-behavior
- https://web.dev/articles/optimize-lcp (LCP image rules, 2.5 s)
- https://web.dev/articles/optimize-inp (200 ms)
- https://web.dev/articles/font-best-practices (font-display, WOFF2, size-adjust)
- https://developer.android.com/guide/topics/ui/accessibility/principles (gesture actions need alternative; no dp size stated there)
- Not verified (pages did not render): Apple HIG 44 pt, Material 48 dp. Kept as "widely cited".
