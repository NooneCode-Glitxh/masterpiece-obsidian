---
description: 'Lookup of how desktop/native software should feel per type (launchers, palettes, tray utilities, game launchers, editors, dashboards, creative tools, JUCE plugin UIs, media players, dev tools, installers, settings apps) plus Windows conventions (Fluent, title bar, tray, snap, DPI). Read before starting any desktop UI.'
tags: [ui-ux]
updated: 2026-12-03
---
# Software by type

Find the row for what you are building, read its feel/input/pitfalls, then the Windows section. Timing numbers: [[responsiveness-and-latency]]. Moments (empty, error, update): [[scenarios-and-states]]. Vocabulary for turning feedback into changes: [[feel-vocabulary]]. Each product still gets its own identity; references show behavior, not looks to copy.

## Recommendations
- Default input model: keyboard-first plus fully usable by mouse; every action reachable by shortcut, shortcuts shown in tooltips and menus.
- Default density: match the type's row below; do not use one density for every app.
- Default: resident/pre-warmed process for anything summoned by hotkey or tray; cold start is the exception.
- Default: remember window rect, last view, sort/filter and panel sizes per app; restore exactly.
- Default Windows stack feel: respect the OS theme (light/dark/high contrast), text scaling and DPI, even when the app has custom chrome.

## Type lookup
| Type | Feel | Density | Navigation | Input | Must-have | Pitfalls | References (reason) |
|---|---|---|---|---|---|---|---|
| Launcher / command palette | Instant, disposable, one text field | Low chrome, high result density (36-44 px rows) | None; one list, Tab/arrows | Keyboard only; hotkey summon; Enter runs, Esc dismisses | Result in <50-100 ms per keystroke; fuzzy + frecency ranking; shows shortcut hints; focus on open; closes on blur | Animations on open; slow first keystroke; no way to learn commands; stealing focus wrongly | Raycast (hotkey summon, results under keystroke, keyboard-only, Tab to actions), Flow Launcher / PowerToys Run (Windows, plugin keywords), VS Code palette (verb search, recent first) |
| System utility / tray app | Quiet, glanceable, out of the way | Compact, popover 300-400 px wide | Flyout from tray; settings in a normal window | Click to toggle; right-click menu; hotkeys | Real tray icon with state; left-click opens flyout, right-click context menu; start-with-Windows option; low idle CPU/RAM (target ~0% CPU idle); single instance | Process always visible and heavy; popover not dismissing on outside click; icon blurry at 16/24/32 px; no exit item | PowerToys (tray + per-tool settings), Everything (instant search, tiny footprint), Windows volume/network flyouts (Fluent popover behavior) |
| Game launcher / library | Content-forward, browsable, a big Play button | Medium; art-led cards, list sidebar | Left sidebar (library/store/friends) + main grid/detail | Mouse and controller/gamepad, keyboard shortcuts secondary | One-click Play on the selected item; install/update state on the tile; download queue with speed and pause; offline mode; fast library render of 100s of items (virtualize) | Ads and store content ahead of the library; slow startup; modal update prompts; heavy web views eating RAM | Steam (library list + game page, download manager), Prism Launcher (instances list, plain), Modrinth App (modern mod instance UI), Playnite (unified library, fast, themeable) |
| Productivity / editor | Calm canvas, tools recede | Medium-high; content gets >70% of the window | Sidebar tree/tabs + palette; breadcrumbs | Keyboard-heavy; Ctrl+K palette; multi-select; undo everywhere | Autosave; multi-level undo; search; split panes; drag-drop; Ctrl+Z always works | Modal dialogs for routine actions; losing state on crash; toolbars with 30 icons | Obsidian (local files, panes, palette), Notion (blocks, slash menu), Linear (keyboard-first, speed as brand) |
| Dashboard / monitoring | Glanceable, trustworthy numbers | High; tiles/rows with small multiples | Filter bar + tabs/sections; drill down | Mouse hover for detail, keyboard filters | Single-value hero + sparkline; units and timestamps; stale-data marker; color never the only signal; stable layout when values change (tabular numerals); sane update rate | Redrawing everything at 60 Hz; rainbow palettes; jumping widths; no "last updated"; alerts with no actionable text | HWiNFO / Task Manager Performance tab (live graphs with plain labels), Grafana (panels, time range picker), Datadog (drill-down) |
| Creative tool: DAW | Dense, professional, low latency, dark | Very high; many small controls | Dockable panels/windows; browser, mixer, timeline | Mouse + keyboard + MIDI; modifiers change drag behavior | Never block audio; exact value entry (double-click, typed); zoom/scroll everywhere; undo; precise snapping; meter that is readable | Hiding transport; lag on drag; tiny hit areas with no zoom; modal dialogs mid-playback | FL Studio (pattern/step workflow, direct manipulation), Ableton Live (clip view, one-window), Reaper (speed, customizable) |
| Creative tool: image/3D editor | Tool-heavy, canvas center | High; toolbars left, properties right, timeline bottom | Workspaces/modes; outliner; properties | Mouse/pen + many hotkeys; viewport nav keys | Viewport at full frame rate while editing; non-destructive history; hotkey to hide UI; pressure/tilt; reset-to-default on every property | Burying common ops 3 menus deep; slow first paint of big files; destroying data on resize | Blender (modes, hotkey-first, outliner+properties), Figma (multiplayer canvas, instant), Photoshop (layers panel convention) |
| Audio plugin UI (JUCE) | Instrument-like, tactile, unfussy | Fixed or scalable panel, 1-3 pages; hit targets >= 24-32 px | Single window; sections not tabs where possible | Mouse drag, wheel, double-click-to-type, Shift fine, Ctrl/Alt reset | See audio section below | Resize breaks layout; knobs that jump; meters that lie; tooltip-less abbreviations | FabFilter Pro-Q (big resizable analyzer, instant interaction), Valhalla plugins (few controls, huge sound, simple UI), Serum (clear signal flow) |
| Media player | Content first, controls hide while playing | Low chrome | Library/queue + now-playing | Media keys, space, arrows to seek; mouse wheel volume | Global media keys; instant play; gapless; remembers position; mini player; system media overlay (SMTC) integration | Controls that never fade; library import that blocks UI; ignoring OS media keys | foobar2000 (fast, configurable), Spotify (queue, devices), VLC (plays anything, but dated UI is the pitfall) |
| Developer tool | Fast, text-dense, scriptable | Very high; monospace; panes | Sidebar + tabs + palette + terminal | Keyboard first; vim/emacs-style options | Palette; fuzzy open (Ctrl+P); problems/logs panel; copyable everything; stable keybindings; extensible | Mouse-only flows; hiding raw output; unselectable text; lag with large files | VS Code (palette, command-everything), Windows Terminal (tabs/panes, GPU text), Zed (speed as the product) |
| Installer / setup wizard | Short, reassuring, linear | Low; one decision per screen | Back/Next/Cancel, step count | Mouse, Enter = Next | Sensible defaults ("Install" one click); show destination; progress with named steps; Finish with Launch checkbox; silent/CLI flags | Bundled offers; asking for choices that can be defaults; no cancel/rollback; admin required for per-user app | VS Code user installer (per-user, no admin), Squirrel/Velopack-style one-click install (no wizard), Inno Setup default (3-5 pages) |
| Settings-heavy app | Orderly, searchable, forgiving | Medium; grouped rows | Left category list (or sections) + search | Mouse + search; instant apply | Search across settings; live apply; reset per item and per section; show changed-from-default; defaults good enough that settings are optional; import/export | One giant scrolling form; Apply/OK/Cancel for things that can be live; jargon labels; settings that need restart with no note | Windows 11 Settings (left nav, rows with description, toggles), VS Code Settings (search, modified indicator), Discord User Settings (left sections, live apply) |

## Launchers and palettes
- Window: ~600-720 px wide, centered on the active monitor, appears in <=100 ms, closes on Esc and on losing focus.
- Row: icon 24-32 px, primary text, secondary dim text, right-aligned shortcut/type hint; selected row always visible with a clear highlight; arrows loop or stop at ends consistently.
- Tab or Ctrl+K reveals actions for the selected result; Enter runs the default. Show the same shortcut everywhere it appears.
- Rank by recency/frequency plus match quality; keep ordering stable between keystrokes where possible so the target does not jump under the cursor.
- Never ask for confirmation for launching; reserve it for destructive commands.

## System utilities and tray apps (Windows)
- Notification area icon: supply 16 and 32 px (plus 24, 48 for high DPI), light/dark-aware glyph; state shown by icon variant or overlay, not tooltip alone.
- Left click: open flyout/popover or toggle; right click: short menu (Open, key toggles, Settings, Exit). Do not make Exit hard to find.
- Single instance: second launch focuses the existing instance.
- Hotkeys via `RegisterHotKey` (system-wide); detect conflicts and let users rebind.
- Idle cost matters: no polling loops under 1 s unless visible; stop timers when hidden. Target near-zero CPU and a small steady memory set (state the measured number in the project notes).
- Startup: use the per-user Run key or Startup task and expose a toggle; start minimized to tray.

## Game launchers (for example a Minecraft launcher)
- Landing view = the instance/profile list with a big Play on the selected one; creating, mods and settings one level deeper.
- Row/tile states: not installed, installing (progress), update available, running (Play becomes Kill/Open), error. Make state legible without hover.
- Show console/log access for modded games ("Open logs" one click); crash report surfaced with a plain-language likely cause, see [[scenarios-and-states]].
- Launch feedback: Play button changes immediately (press <=16 ms), then "Starting..." with named phases; do not let a second click spawn a second game.
- Account/sign-in handled in a corner chip, not a wall; offline play where legal.
- Pitfall: web-view store pages slowing the library; load the library first and stream the rest.

## Productivity apps and editors
- The content area owns the center; chrome collapses (focus mode). Persist panel sizes.
- Command palette plus slash/quick-insert menus beat deep menus. Show shortcuts inline.
- Drag-and-drop everywhere that makes sense (files into the window, reorder lists) with a visible drop target.
- Undo history is a feature; autosave and recovery are table stakes ([[scenarios-and-states]]).

## Dashboards and monitoring
- One hero number per panel (large, tabular numerals), unit, trend sparkline, timestamp; the eye finds the abnormal item first (color + icon + position, never color only).
- Update rate: 1 Hz is enough for most system metrics (rule of thumb); animate value changes under 200 ms or not at all; do not rewrite the DOM/visual tree per sample.
- Keep layout stable: fixed-width numeric columns, reserved space for 3-digit growth.
- Time range control top-right; hover crosshair shows exact values; pause live view to inspect.
- Chart color and form rules: use the `dataviz` skill.

## Creative tools
- Preserve flow: no modal dialogs during playback/stroke/render; operations are undoable; heavy ops are cancelable and run off the UI thread ([[responsiveness-and-latency]]).
- Direct manipulation first (drag the thing), numeric entry second (double-click/typed value), reset third (Ctrl/Alt-click or double-click to default).
- Modifier keys change drag mode and must be discoverable (status bar hint line).
- Panels dock/undock and remember layouts; workspaces per task.

## Audio plugin UIs (JUCE)
- Scaling: `AudioProcessorEditor` with `setResizable(true, ...)`, `setResizeLimits(minW, minH, maxW, maxH)` and a fixed aspect via `ComponentBoundsConstrainer::setFixedAspectRatio`, or offer discrete sizes (100/125/150/200%). Draw from vector paths/SVG or scale-aware filmstrips so it is crisp at 4K; handle `Desktop::getInstance().getGlobalScaleFactor()` and per-monitor DPI.
- Persist editor size in the plugin state; restore on reopen. Some hosts resize the window on their own (FL Studio, Cubase, Reaper behave differently); test in the target hosts and always make layout a function of current size, not fixed pixels.
- Knobs: vertical drag (not circular) is the convention; Shift or Ctrl for fine; mouse wheel; double-click resets or types a value; right-click for MIDI learn/automation; value readout on hover/drag in real units (dB, Hz, ms). Use `Slider::setVelocityBasedMode` sparingly. Respect `AudioParameter` ranges and skew (log for Hz).
- Meters: peak with fast attack, ~300 ms-1.5 s release for the UI (rule of thumb), peak-hold tick, clip indicator that latches until clicked, labelled dB scale; refresh 30-60 Hz from atomic data, never from the audio thread ([[responsiveness-and-latency]]).
- Bypass and A/B visible; preset browser with prev/next; undo of parameter edits via `UndoManager` where the host does not.
- Hit targets: >= 24-32 px for knobs, with generous drag area; text >= ~11-12 px at 100% scale.
- Host constraints: no modal windows or native dialogs that block the host UI thread for long; file choosers async (`FileChooser::launchAsync`); keyboard focus passes to the host for transport (space) unless a text field is focused; test in a scan with `pluginval`.
- Visual: plugins live in a DAW full of dark UI; custom identity still wins ([[style-catalog]]), but keep contrast readable on a dim studio screen.
- References: FabFilter (resizable, interactive display is the control), Valhalla (minimal controls, plain labels), Soundtoys (skeuomorphic with clear function).

## Media players
- Hide chrome during playback after ~2-3 s idle; show on mouse move/key. Seek bar: click and drag, hover preview/time, keyboard arrows seek 5-10 s, J/K/L style where it fits.
- Integrate OS media: global media keys and the Windows System Media Transport Controls (`SystemMediaTransportControls`) so the overlay shows title/art.
- Volume wheel on the control; remember volume and position per item.

## Developer tools
- Everything copyable; logs searchable and filterable by level; monospace with ligatures optional; line-height ~1.4-1.6 (rule of thumb).
- Stable keybindings, documented, rebindable; palette lists every command with its shortcut.
- Output panes never freeze on large output: virtualize and cap the buffer.

## Installers and setup wizards
- Prefer no wizard: per-user install, no admin, one click, launch the app, ask preferences inside the app on first run.
- If a wizard is needed: Welcome (skip if possible) > Location (default shown) > Install (progress) > Finish (Launch checkbox). Back works until install starts. Never preselect third-party offers.
- Progress names the step; failure rolls back cleanly and offers "Copy log". Silent install flags (`/S`, `/VERYSILENT`) for IT.
- Code-sign installer and binaries so SmartScreen does not show "unknown publisher" (user-visible trust issue). Details: [[scenarios-and-states]] updates.

## Settings-heavy apps
- Order by what people change most; advanced behind a disclosure. Each row: label, one-line description, control right-aligned (Windows 11 Settings pattern).
- Search box at top that finds settings by synonym and jumps to the row.
- Live apply with undo/reset-to-default per row; mark modified rows (VS Code dot). Restart-required settings say so on the row, with a Restart button.
- Dangerous or machine-level settings are separated and explained.

## Windows conventions (Fluent / WinUI)
- Title bar (Microsoft docs): standard height 32 px; 48 px when it contains a search box or account picture. Icon 16x16 at 16 px from the left edge; title 16 px after the icon in Caption text; empty title-bar space is draggable; right-click on empty area shows the system menu; double-click toggles maximize. Caption buttons: Minimize/Maximize/Restore/Close with full-bleed hover backplates and rest/hover/pressed/active/inactive states; elements go semi-transparent when the window is inactive. Mica is the default backdrop and apps are encouraged to blend the title bar into the window.
- Custom chrome (Electron/Tauri/WPF): keep the real caption buttons' behavior, double-click maximize, drag region, resize borders (>= ~6-8 px hit area), Aero Snap and Win11 Snap Layouts (hover on Maximize button) working. Dropping native frame often breaks Snap Layouts unless the maximize button reports `HTMAXBUTTON`.
- Type ramp (Windows 11, Segoe UI Variable, epx size/line-height): Caption 12/16, Body 14/20, Body Strong 14/20 semibold, Body Large 18/24, Subtitle 20/28, Title 28/36, Title Large 40/52, Display 68/92. Regular for most text, Semibold for titles; no Bold or Italic in the ramp; sentence case; minimum 12 px Regular / 14 px Semibold; 50-60 characters per line for reading text. A custom font is fine for brand surfaces; use Segoe UI Variable for system-like controls.
- Layout: multiples of 4 epx for sizes, margins and positions so edges stay pixel-aligned at 125%/150%/175% scale (text excepted). Breakpoints by window width: Small <= 640, Medium 641-1007, Large >= 1008 epx; design for the app window, not the monitor.
- DPI scaling: declare per-monitor v2 DPI awareness (WPF: app manifest `PerMonitorV2`; Electron handles it; Tauri via WebView2), use vector icons (Segoe Fluent Icons font or SVG) and multi-size .ico (16, 20, 24, 32, 48, 256), test at 100/125/150/200% and when dragging between monitors of different scale. Support OS text scaling (Settings > Accessibility > Text size): title bar and rows grow.
- Theme and contrast: follow the OS light/dark and high-contrast themes (`SystemColors` for high contrast); accent color from the OS accent unless the product identity overrides it deliberately.
- Snap and multi-window: set a sensible minimum size (e.g. ~480x360 for utilities) so snapped quarter/half layouts do not clip; layouts reflow rather than scroll horizontally.
- Taskbar: progress overlay and jump list for long tasks/recents; badge only for needs-attention items.
- Context menus and keyboard: standard shortcuts (Ctrl+C/V/Z/F, F2 rename, Del, F5 refresh, Alt+Enter properties, Ctrl+, for settings is a VS Code/Win convention, not Windows-wide); Esc closes dialogs/popups; focus visuals visible.
- Sound/haptics: no system beeps for in-app events unless the product is audio.

## Gotchas
- Electron/Tauri custom title bar looks right but loses Snap Layouts, drag-to-edge snap or window shadow; verify each after restyling.
- WPF `AllowsTransparency=true` kills hardware rendering performance in some setups; prefer `WindowChrome` with DWM backdrop.
- Tray apps on Windows 11: icons can be hidden in the overflow; tell the user once how to pin it.
- A launcher that animates open or loads results lazily never feels like Raycast, whatever its looks.
- Plugin UIs designed at one fixed pixel size look blurry at 150-200% DPI or in hosts that scale the window; design vector-first.
- Tabs/sidebars chosen by habit; pick the navigation model the type row says, not the one you used last.

## Related
- [[perf-first-desktop]] — thread rules for WPF, Tauri and Electron builds
- [[websites-by-type]] — same lookup for sites
- [[game-ui-by-genre]] — same lookup for games
- [[motion-and-timing]] — motion budget per app type
- [[lt-component-spacing-specs]] — exact control sizes, window chrome and Windows type ramp numbers
- [[ui-ux-lessons]] — layout and small-window checks that missed real bugs

## Sources
- https://learn.microsoft.com/en-us/windows/apps/design/basics/titlebar-design
- https://learn.microsoft.com/en-us/windows/apps/design/signature-experiences/typography
- https://learn.microsoft.com/en-us/windows/apps/design/layout/screen-sizes-and-breakpoints-for-responsive-design
- Per-product behaviors, JUCE API names (`setResizeLimits`, `ComponentBoundsConstrainer`, `FileChooser::launchAsync`), Win32 details (`RegisterHotKey`, `HTMAXBUTTON`, `ITaskbarList3`) are from working knowledge, not fetched here.
