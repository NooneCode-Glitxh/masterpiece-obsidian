---
description: 'Layout blueprints with measurements: website section rhythm and widths, header/footer heights, desktop app window anatomy (title bar, sidebar, toolbar, settings page), game menu and HUD safe areas (TV 5%/10%, tvOS 60/80 pt), mobile safe areas, plugin panels. Read when laying out a whole page or screen.'
tags: [ui-ux, layout, typography, blueprints, safe-area]
updated: 2026-12-03
---
# Page and Screen Layouts

Tags: **[src]** read this session, **[rule]** Claude's judgment, **[unverified]** from memory.

## Recommendations
- Phone first; judge on 390 x 844 and 360 x 800 ([[mobile-web-patterns]]), then 1440 desktop.
- One primary action per screen; first screen shows what it is and the main action ([[websites-by-type]]).
- Design for the app window, not the monitor (Windows) **[src]**. Each product its own look; these are skeletons, not styles.

## How-to / examples

### Website blueprint
| Part | Phone (390) | Tablet (768) | Desktop (1280-1440) |
|---|---|---|---|
| Side margin | 16 | 24-32 | auto, container 1120-1280 [rule] |
| Header height | 56-64 | 64 | 64-80 |
| Hero padding (top/bottom) | 48-64 | 80 | 96-128 |
| Section padding (top/bottom) | 48-64 | 64-80 | 96-128 |
| Gap between cards | 16 | 20-24 | 24-32 |
| Footer padding | 32-48 | 48 | 64; columns 2-4 |
| Body text | 16 | 16-17 | 17-18 |
[rule] All values; spacing ladder from [[lt-spacing-systems]]. Breakpoints: 640/768, 1024, 1280 (Primer: 544, 768, 1012, 1280, 1400 **[src]**).
- Rhythm: alternate dense and airy sections; keep the same section padding in one product (not 80, 96, 112 at random).
- Section anatomy: eyebrow (12-13 caps, +8% tracking) 8-12 above H2; H2 then 12-16 then lede (18-20, max 60ch); content 32-48 below the lede.
- Hero: H1 clamp(2.25rem, 1.6rem + 3vw, 4.5rem), lede max 52-60ch, CTA row 8-12 gap, 32-40 below lede; media on the right >= 1024.
- Content widths: prose 65ch; cards grid min column 260-300 (`repeat(auto-fit, minmax(280px, 1fr))`); full-bleed bands inside a centered container.
- Sticky header: 56-64 + `scroll-padding-top` equal to header height so anchors do not hide under it.
- Local-business phone: sticky call bar 56-64 + `env(safe-area-inset-bottom)` ([[mobile-web-patterns]]).

### Desktop app window anatomy (Windows)
```
+--------------------------------------------------+
| title bar 32 (icon 16, 16 inset; 48 with search) |
+---------+----------------------------------------+
| nav     | header 52 (page title Title 28/36)     |
| pane    +----------------------------------------+
| 48 / 320| content, margins 24 (12 when pane is   |
| compact | minimal); cards 12 apart; 16 text inset |
|         |                                        |
+---------+----------------------------------------+
```
- Title bar 32 high, icon 16 x 16 at 16 inset, title 16 after icon in Caption; 48 with search box or account picture **[src: Microsoft Learn title bar]**.
- NavigationView: expanded pane at >= 1008, icon-only 641-1007, menu button only <= 640; page header area 52 high; content margin 12 in minimal mode, 24 otherwise **[src]**. Pane 48 / 320 **[unverified]**.
- Minimum window size [rule]: 640 x 480 for tools; 960 x 600 for apps with a sidebar; remember window and position (persistence).
- Toolbar [rule]: 40-48 high, icon buttons 32-36 with 4-8 gap, 1 px divider below; groups 12-16 apart.
- Status bar [rule]: 24-28 high, caption text 12.
- Settings page [rule]: single column, max 560-720 px centered or left-aligned beside the nav; group header (Body Strong 14/20 or Subtitle) 24-32 above, 8-12 below; each setting row 48-64 high with label left (Body), description under it (Caption, 60-70% opacity), control right-aligned, 12 between rows, grouped in a card (radius 4-8, 1 px border); Windows cards sit 12 epx apart **[src]**.
- Resize borders hit area >= 6-8 px for custom chrome ([[software-by-type]]).
- Never put controls at the bottom edge of a macOS window (people drag it off screen) **[src: Apple HIG layout]**.

### Game menus and HUD
| Area | Rule |
|---|---|
| Xbox/TV action safe | inner 95% of the frame (5% margin); title-safe inner 90% (10% margin) for menus, text and critical HUD; at 1080p title-safe is 1720 x 1000; system UI can use outer 32 px left/right and 8 px top/bottom **[src: Xbox dev docs via search summary]** |
| tvOS safe area | inset primary content 60 pt top and bottom, 80 pt sides **[src: Apple HIG layout]** |
| tvOS focus grids | 40 pt horizontal gutters, >= 100 pt vertical between rows; focused items grow so leave gaps **[src]** |
| PC | margin 24-48 px at 1080p [rule]; allow a UI scale slider |
| Steam Deck 1280 x 800 | text 12+ px at least; keep corners 24+ in [rule] ([[game-menus-and-hud]]) |
| Mobile | thumbs: controls in the bottom corners, 44+ pt targets, keep the middle clear ([[game-menus-and-hud]]) |
- Corner zones [rule]: top-left identity (health, name), top-right system/minimap/currency, bottom-left chat/log or movement stick, bottom-right actions/abilities, bottom-center hotbar, center clear. Keep the eye path short: gameplay-critical info within the central 60%.
- Menu list [rule]: one column of 5-7 items left or center, item height 48-64 at 1080p, gap 8-16, text 26 on TV (see [[game-menus-and-hud]]), focus state visible from across the room (2-4 px outline + scale 1.05).
- Roblox: use `UIPadding` and scale-based containers; respect `ScreenGui.ScreenInsets`/`GuiService` insets for the top bar and notches **[unverified]** ([[ui-and-feel]]). Godot: `MarginContainer` with theme constants, `Control` anchors preset "full rect", scale with `canvas_items` stretch ([[godot4-patterns]]).
- Safe margins from the screen edge apply to text and critical HUD only; backgrounds bleed to the edge.

### Mobile
- Safe areas: `viewport-fit=cover` then `env(safe-area-inset-*)`; bottom bar 56-64 + inset ([[mobile-web-patterns]]).
- Window classes (dp width): compact < 600, medium 600-839, expanded 840+ **[src: developer.android.com]**; switch tab bar to sidebar when space allows, keep the same functions **[src: Apple HIG layout]**.
- Edge margin 16; list row 56-72 with two lines; sheet handle 4 x 32; bottom sheet radius 16-28 [rule].
- Keyboard up: the input stays visible; fixed bars hide.
- Orientation: do not lock unless a game needs it; even landscape-only games must resize well **[src: Apple HIG layout]**.

### Plugin UI panel (JUCE)
- Base size on the 8 px grid, e.g. 480 x 300 ([[juce-plugin-editor-ui-performance]]); scale the whole editor, save width in state.
- [rule] Panel padding 12-16; section gap 8-12; knob 48-64 px diameter with 8-12 px gap below to the label (11-12 px) and 4 to the value readout (12-13 tabular); knobs in rows on a 8 px grid with equal column widths (knob + 16-24 gap); section headers 11-12 caps +8% tracking; 1 px section outlines at low opacity.
- Meters 8-12 wide, tick labels 10-11; tooltips on hover only, never required for reading a value.
- Hit area: knobs >= 24-32, whole knob draggable plus double-click reset ([[software-by-type]]).
- Preset bar 28-32 high on top; resize handle bottom-right 16 x 16.

## Gotchas
- A 100vh hero with the URL bar showing hides the CTA; use `svh` ([[mobile-web-patterns]]).
- Safe-zone ignoring: text at 3% from a TV edge gets cropped on overscan screens.
- Fixed sidebar widths in px with a flex content area need `min-width: 0` on the content.
- Content margins that change at each breakpoint by random amounts; use the ladder.
- Putting the settings control far right on a 1600 px page; cap the row width (560-720) so label and control stay together.

## Related
- [[lt-alignment-and-grids]] — columns and alignment
- [[lt-spacing-systems]] — gap values
- [[lt-component-spacing-specs]] — component sizes
- [[game-ui-by-genre]] — HUD by genre
- [[game-menus-and-hud]] — menu behavior and text minimums
- [[websites-by-type]] — what each site type needs first
- [[software-by-type]] — app types and Windows chrome
- [[juce-plugin-editor-ui-performance]] — plugin window as a layout case

## Sources
- https://learn.microsoft.com/en-us/windows/apps/design/basics/titlebar-design
- https://learn.microsoft.com/en-us/windows/apps/design/controls/navigationview
- https://learn.microsoft.com/en-us/windows/apps/design/basics/content-basics
- https://developer.apple.com/design/human-interface-guidelines/layout (tvOS 60/80 pt, grids, mac bottom edge, size classes)
- https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes
- https://devdocs.xbox.com/build/core-features/graphics/overviews/screen-areas (seen in search results only; page body not opened)
- https://primer.style/foundations/primitives/size (breakpoints)
- Blocked: learn.microsoft.com designing-for-tv page (404); Roblox ScreenInsets docs not read.
