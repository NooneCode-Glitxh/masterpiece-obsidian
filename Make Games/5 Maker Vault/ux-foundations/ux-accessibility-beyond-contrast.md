---
description: 'Accessibility past color contrast: keyboard navigation and focus order, focus-visible, screen reader basics, the ARIA rules, WCAG 2.2 target size (24 px min, 44 px recommended), reduced motion, color blindness simulation, and the Game Accessibility Guidelines. Read before shipping a site or app, or when a user cannot tab, zoom or hear.'
tags: [ux-foundations, accessibility]
updated: 2026-12-03
---
# Accessibility beyond contrast

Contrast, focus appearance and the WCAG 2.2 table are already in [[performance-and-a11y]] and [[color-perception-and-contrast]]. This note covers the rest. Accessibility also reduces legal risk for business sites (not legal advice).

## Recommendations
- Build 44 px targets for phone controls; treat 24 px as the floor.
- Test with the keyboard before every site delivery: it takes 2 minutes.

## How-to / examples

### Keyboard in 2 minutes
1. Put the mouse away. Press Tab from the top of the page.
2. Every link, button and field is reachable, in an order that follows the visual order (WCAG 2.4.3 Focus Order, level A).
3. You can always see where focus is (2.4.7, AA).
4. Enter or Space activates buttons; Enter follows links; Esc closes dialogs; arrow keys move in menus and radio groups.
5. No keyboard trap: you can always tab out.
- Order comes from source order. Fix the HTML, not `tabindex`. Positive tabindex values are a listed failure (F44) when they break meaning [src W3C].
- Use `tabindex="0"` only to make a custom control focusable; avoid a focusable wrapper around a focusable button (focus appears twice) [src].
- Skip link: first focusable item "Skip to main content" saves keyboard users from tabbing through the nav.
- Modal: focus moves in, stays inside, returns to the trigger on close. The HTML `<dialog>` element does most of it (W3C technique H102) [src].
- `:focus-visible` shows the ring for keyboard, not for mouse clicks. Never `outline: none` without a replacement (full CSS in [[performance-and-a11y]]).

### Semantics and screen readers
- Use the right element: `<button>` for actions, `<a href>` for navigation, `<nav>`, `<main>`, `<h1>` to `<h3>` in order, `<label>`, `<table>` for tables.
- Every image gets `alt` (empty `alt=""` if decorative). Icon-only buttons get an accessible name (`aria-label`).
- Page language `<html lang="en">`, a `<title>` per page, one `<h1>`.
- Test with a free screen reader: NVDA on Windows (not run this session). Listen to one page, one form.

### ARIA rules (W3C "Using ARIA") [src]
1. First rule: if a native HTML element already does it, use that instead of adding ARIA.
2. Do not change a native element's semantics unless you have no choice.
3. Every interactive ARIA control must work with the keyboard.
4. Do not put `role="presentation"` or `aria-hidden="true"` on focusable elements.
- "No ARIA is better than bad ARIA." Common valid uses: `aria-label` on icon buttons, `aria-current="page"`, `aria-expanded` on a menu toggle, `aria-live="polite"` for status messages like "Sent".
- Errors: link the message with `aria-describedby` and set `aria-invalid="true"` (see [[ux-forms-and-validation]]).

### Target size (WCAG 2.2, 2.5.8 AA) [src]
- At least 24x24 CSS px, except: enough spacing (a 24 px circle on the target touches no other target), an equivalent control elsewhere on the page, inline in a sentence, browser default control, or essential.
- Recommended for phones: 44x44. Make the hit area bigger with padding, not only the icon.

### Motion
- `@media (prefers-reduced-motion: reduce)` swaps or removes animation; widely supported since January 2020; set on Windows 11 under Settings > Accessibility > Visual effects > Animation effects [src MDN].
- Parallax, big zooms, auto-moving carousels and shaking are the usual triggers (vestibular disorders). Offer a pause on anything moving over 5 seconds (WCAG 2.2.2, not re-fetched).
- Flashing: no more than 3 flashes in 1 second (WCAG 2.3.1); see [[motion-and-timing]] and [[motion-attention-and-visual-limits]].
- Three.js scenes (for example an animated 3D hero scene): respect the media query by slowing or pausing the camera drift (judgment).

### Color blindness
- Never rely on color alone: add icon, text or pattern. Rates and types in [[color-perception-and-contrast]].
- Simulate for free: Chrome DevTools > Rendering > "Emulate vision deficiencies" (not re-verified this session); Blender's color management view and OBS are not simulators. Coblis and Color Oracle are well-known free tools (not checked).

### Games
- Game Accessibility Guidelines (since 2012, studios plus specialists plus academics) sorts items into Basic, Intermediate, Advanced [src]. Prioritized solo-dev list in [[game-onboarding-and-accessibility]]: subtitles with background, remappable controls, no color-only info, large UI text.

### Text and zoom
- Layout must survive browser zoom to 200 percent and text spacing changes without clipping; use rem and flexible containers (WCAG 1.4.4 and 1.4.12, not re-fetched).
- Line length and size basics in [[lt-line-height-length-and-tracking]].

## Gotchas
- Custom div "buttons" with a click handler: no keyboard, no role.
- Hiding focus rings because the design "looks cleaner".
- Placeholder-only labels, icon-only buttons with no name.
- Auto-playing audio or video without a stop control.
- Overlays (cookie banners, chat widgets) that trap focus or cover content on phone.
- Automated checkers (axe, Lighthouse) catch only a part of issues; the keyboard pass finds the rest. Share of issues caught was not checked.

## Related
- [[performance-and-a11y]] — contrast, focus ring CSS, WCAG AA table
- [[color-perception-and-contrast]] — color vision
- [[game-onboarding-and-accessibility]] — game-specific list
- [[ux-forms-and-validation]] — labels, errors, autocomplete
- [[motion-and-timing]] — durations and reduced-motion habits
- [[mobile-web-patterns]] — touch targets on phone
- [[lt-line-height-length-and-tracking]] — readable text

## Sources
- https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html — 24x24 and its exceptions, checked 2026-12-03
- https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html — 2.4.3, tabindex, dialog technique, checked 2026-12-03
- https://www.w3.org/TR/using-aria/ — rules of ARIA use, checked 2026-12-03
- https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion — syntax, support, Windows setting path, checked 2026-12-03
- https://gameaccessibilityguidelines.com/ — Basic/Intermediate/Advanced structure, checked 2026-12-03
