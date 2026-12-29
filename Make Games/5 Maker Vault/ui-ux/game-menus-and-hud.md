---
description: 'Game menu and HUD specifics: main/pause/settings contents players expect, inventory/shop screens, HUD zones, controller vs mouse vs touch navigation and focus states, text sizes for PC/TV/Deck/mobile, scaling, screen transitions. Read before building any game menu, settings page or HUD.'
tags: [ui-ux]
updated: 2026-12-03
---
# Game menus and HUD

Tags: **[src]** = in a page I read; **[snip]** = search snippet only; **[rule]** = rule of thumb. Genre feel: [[game-ui-by-genre]]. Teaching and accessibility options: [[game-onboarding-and-accessibility]]. Timing numbers: [[motion-and-timing]], [[responsiveness-and-latency]]. Roblox specifics: [[ui-and-feel]]. Godot look: [[moody-3d-look-godot]].

## Recommendations
- **Press feels instant:** menu focus and press feedback on the same frame as input; transitions never block input (the screen can still be animating when the next press is accepted) **[rule]**. Apple HIG: a virtual control "feels unresponsive without a visual and physical press state", with a glow visible even under the finger, plus sound/haptics **[src]**.
- **Main menu:** Continue / Play at the top and already focused. GAG basic: let the game start without navigating multiple menu levels (Civ 5's quick start is the cited example) **[src]**. Order: Continue, New Game / Play, Settings, Credits, Quit. Quit can be absent on mobile/web.
- **Pause menu:** Resume focused, Settings, Restart/Return to menu, Quit. The Menu/Start button opens pause; B/Esc closes it (Apple HIG controller mapping: Menu = settings or pause, B = cancel/back) **[src]**. Pause freezes gameplay except menu animation (use unscaled time/`process_mode` always in Godot).
- **Remember everything:** all settings persist between sessions, applied before the first frame of the next launch (GAG basic) **[src]**.
- **Minimum text** (body height in px = ascender+x-height+descender, per Xbox XAG 101) **[src]**: console/TV 26 px at 1080p (52 at 4K); PC/VR 18 px at 1080p (36 at 4K); mobile 18 px at 100 DPI, 36 at 200, 72 at 400 (scale linearly). Steam Deck Verified: smallest character never under 9 px high at 1280x800, Valve recommends 12, readable at 12 in / 30 cm **[src]**. GAG cites Amazon 10-foot UI: 28 px minimum at 1080p, "as a minimum rather than a target" **[src]**. Suggested default: 26 px at 1080p on anything that may be played on a TV (party game shared screens), 18 px otherwise, and scale text via a user slider up to 200% **[rule built on XAG]**.
- **Touch targets:** frequent virtual controls 44x44 pt minimum, secondary (menus) 28x28 pt (Apple HIG game controls) **[src]**. Keep thumbs out of the middle of the screen.

## Settings players expect (default checklist)
| Group | Include | Notes |
|---|---|---|
| Audio | Master, Music, SFX/Effects, Voice sliders (0-100) | Separate effects/speech/music controls are a GAG basic item **[src]**. Mute-on-focus-loss toggle for PC **[rule]**. Preview sound when a slider is released. |
| Graphics (PC) | Resolution, fullscreen/windowed/borderless, VSync, FPS cap, quality preset, render scale | Windowed mode is a GAG intermediate item (compat with overlaid on-screen keyboards) **[src]**. Apply live; show a 10-15 s revert prompt only when changing resolution **[rule]**. |
| Controls | Full remap for keyboard/mouse and gamepad, sensitivity, invert Y, toggle vs hold options, reset to default | Remap is a GAG basic item; offer presets plus custom; system-level remap is a safety net not a substitute **[src]**. Show conflicts, don't silently swap. |
| Camera / FOV (3D) | FOV slider, camera shake amount/off, head-bob off, motion blur off | GAG: default FOV set for the viewing environment, and let it be adjusted **[src]**. Reduced-motion toggles in [[game-onboarding-and-accessibility]]. |
| Gameplay | Difficulty/assists, auto-aim, aim assist strength, hints on/off, language | Difficulty changeable mid-game is a GAG intermediate item **[src]**. |
| Text / UI | Subtitles on/off + size + background, UI scale, text size, font (sans option), contrast/colour choice | Subtitles should be on-able before any sound plays (GAG intermediate) **[src]**. |
| Accessibility | Colourblind aids, flash effects off, hold-to-toggle, game speed | See other note. |
| System | Reset all, credits, version, data/privacy, delete save with confirm | Confirm destructive actions; never default-focus the destructive button **[rule]**. |
Keep sections as tabs or a left list; show a one-line description for the focused setting; "Reset to default" per section.

## HUD layout zones
- Keep **centre clear**; critical gameplay info (health, ammo, objective) near the screen edges within a **safe margin** so TVs/overscan and phone notches don't clip it. Exact title-safe percentages: Microsoft's safe-zone page 404'd for me, so use a configurable "HUD margin" slider, default ~5% **[rule]**.
- Zones: top-left status/identity, top-right minimap/objective, bottom-left health/resource, bottom-right ammo/ability, bottom-centre hotbar/prompts, centre-low context prompts, mid-edges for notifications/killfeed **[rule]**. Mobile: keep info out of the bottom corners where thumbstick and jump live ([[ui-and-feel]]); place secondary controls at top; hide controls that don't apply (Apple HIG) **[src]**.
- Contextual prompts appear near the interactable and show the **active input's glyph** (Steam Deck Verified requires glyphs matching Deck/Steam Controller/Xbox) **[src]**. Prefer symbols over text for controller buttons (Apple HIG) **[src]**. Swap glyphs the instant the last-used device changes.
- Text over the world: outline or backing plate; XAG's Fenyx example uses a black outline for any background **[src]**. Allow a HUD opacity/size slider and an "on-demand HUD" option for immersion fans **[rule]**.
- Never put essential temporary info outside the player's eye line (GAG intermediate) **[src]**.

## Inventory and shop screens
- **Layout:** item grid or list left, detail + actions right, currency always visible top. Show the stat **comparison** vs equipped on hover/focus **[rule]**. Hold state is visible: equipped marker, new-item dot, locked with reason.
- **Controller:** shoulder buttons switch tabs, stick/d-pad moves selection, A activates, B backs out (Apple HIG UI mapping) **[src]**. Remember the last focused slot per tab.
- **Shop (esp. Roblox/mobile):** big icon cards, price on the card, one-tap buy with a confirm only for real-money or irreversible; show owned/can't-afford states differently (not just grey, add a label). Never hide the real price. Retention/shop mechanics: [[monetization-and-retention]].
- Sorting/filtering as soon as lists pass ~20 items **[rule]**.

## Controller vs mouse vs touch navigation
| Input | Rule | Detail |
|---|---|---|
| Controller | Every screen fully navigable with d-pad/stick; one focus always exists | Focus ring must be visible at 10 ft: scale 1.05-1.1 + bright outline + sound **[rule]**; wrap or clamp edges consistently; GAG: all UI reachable with the same input method as gameplay **[src]** |
| Mouse/keyboard | Hover = same visual as focus; Tab/arrows also work; Esc = back | Single-key shortcuts (I inventory, M map) and nearby-key placement (Apple HIG keyboards) **[src]**; let players rebind |
| Touch | No hover-only information; targets per above; tap = act, long-press for secondary | Show movement stick where the thumb lands; camera by direct drag (Apple HIG) **[src]**; combine actions into taps/holds rather than multi-button chords **[src]** |
| Detect | Track last-used device; switch prompts and focus mode on it | A mouse that moves while a controller focus is active should hand over without flicker **[rule]** |
Interactive elements needing accuracy should be stationary (not drifting targets) (GAG intermediate) **[src]**. Also provide a visible indication that something is interactive.

## Scaling and resolutions
- Design at 1920x1080 as the base and anchor/scale everything; Steam Deck is 1280x800 (preferred) or 1280x720 per Valve **[src]**. Test 16:9, 16:10 (Deck), 21:9, and phone portrait/landscape.
- Use an integer **UI scale** setting (e.g. 75-200%) rather than only auto-scaling; XAG wants text scalable to 200% of default without losing content, no two-direction scrolling **[src]**.
- Godot: `canvas_items` stretch mode with `expand` aspect and anchors/containers; keep UI outside a low-res 3D SubViewport so text stays sharp ([[moody-3d-look-godot]]). Roblox: Scale + UISizeConstraint ([[ui-and-feel]]).
- Text blocks: line width under 80 characters, line spacing at least 1.5, paragraph spacing at least 2x line spacing, letter spacing at least 0.12 em, word spacing 0.16 em (XAG 101 minimums when no user controls) **[src]**. Left-aligned, not centred or justified for paragraphs **[src]**. Sentence case, not ALL CAPS for sentences **[src]**.
- Provide a plain readable font option if the theme font is stylised (XAG) **[src]**.

## Transitions between screens
- Menu-to-menu: 120-250 ms slide/fade; modal pop 150-200 ms scale from 0.95 **[rule; see [[motion-and-timing]]]**. Hero transitions (game start, level load) 0.4-0.8 s max and skippable.
- Keep the previous screen's focused item visible during the move so orientation holds.
- Loading: show progress or a looping animation; if tips are shown they must meet text-size rules (XAG mentions loading-screen text) **[src]**. Preload next-screen assets during the transition.
- Always allow **skip** for cutscenes and animations on repeat viewings **[rule]**.
- Pausing must not reset camera or desync animations; resume with a 0-3 s countdown only in action games where unpause is hazardous **[rule]**.

## Gotchas
- Platform nav rules differ: Xbox/PlayStation swap confirm/cancel in some regions; Apple HIG says A confirm, B cancel **[src]**; on a PlayStation layout use the platform's convention.
- Launcher screens before a game must also be controller-navigable on Steam Deck; Valve recommends avoiding a launcher at all **[src]**.
- Text-entry on controller needs the platform on-screen keyboard or built-in entry **[src]**.
- A slider with no numeric readout is hard for keyboard users; show the value.
- Don't rely on hover to reveal settings help; show help on focus.
- Apply-and-forget bugs: settings saved but applied after first frame cause flashes; load before showing the window.

## Related
- [[game-feel]] — hit and press feedback for menus and HUD
- [[icon-systems]] — HUD icon grid and stroke rules
- [[lt-page-and-screen-layouts]] — TV safe areas, HUD corner zones and menu spacing
- [[gl-input-design]] — engine-independent action mapping and rebinding
- [[attention-and-cognitive-load-limits]] — how much a HUD can ask the eye to track
- [[ui-ux-lessons]] — menu and settings sheet bugs found late

## Sources
- Xbox Accessibility Guideline 101 (text display; archived copy): https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101 (read)
- Steam Deck Verified requirements: https://partner.steamgames.com/doc/steamdeck/compat (read)
- Apple HIG Game controls: https://developer.apple.com/design/human-interface-guidelines/game-controls (read)
- Game Accessibility Guidelines: https://gameaccessibilityguidelines.com/basic/ , /intermediate/ , /use-an-easily-readable-default-font-size/ , /allow-controls-to-be-remapped-reconfigured/ , /ensure-that-all-settings-are-saved-remembered/ , /allow-the-game-to-be-started-without-the-need-to-navigate-through-multiple-levels-of-menus/ (read)
- Not verified: Microsoft Xbox title-safe percentages (page 404), Roblox UI design docs (404); rule-of-thumb timings are mine, not from a source.
