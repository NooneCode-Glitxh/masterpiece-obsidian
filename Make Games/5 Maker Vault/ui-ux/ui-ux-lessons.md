---
description: 'Reusable UI lessons: words that do not fit at small window sizes, layout checks that can fail, controls that jump when a setting changes, empty states that return before drawing, toasts over controls, 24-hour clocks, untracked feature requests, motion and hero-effect pitfalls. Read before building or checking any app screen, settings sheet, game menu or marketing page.'
tags: [lessons, ui-ux, layout, testing, settings]
updated: 2026-12-03
---
# UI and UX lessons

Screen bugs that are easy to ship or catch only at the last check, and defaults that make most screens better. The sections run from checks to repeat on every screen, to defaults for marketing and game pages, to still-open issue types.

## Check every time
- Buttons and links are never covered by decoration (a tilted bar, a marquee, a sticker). Check the hero buttons at desktop and phone width.
- **Canvas and demo drawings stay inside their own box.** A chart or trace that runs across the whole screen and through the words looks broken. Clip every drawing to its element (`overflow: hidden` on the wrapper, `ctx.clip()` to the plot area) and look once at desktop and phone.
- **Every screen is checked at the smallest supported size, not just the target.** Typical symptoms: words run past their panel; names drop out at a narrower width; a list shrinks rows below a usable height; a heading runs under its keys; truncated words ("Not enoug..."). Causes: label widths guessed at a fixed pixels-per-character; rows that shrink cells with no floor; a row count that sums everything instead of taking the largest. Fix: measure the widest real word and size from that. Check: a layout check that runs every screen at 1920x1080, 1280x720 and 1024x640, plus a low-quality mode.
- **The layout check must be able to fail.** A layout check can have gaps: partial clips missed, one side bar never checked, no overlap check, a text rule that ignores clipping, a verify script that runs no screen steps, an error grep that never matches colored logs. Fix: close each gap, then plant a break for each and prove the check fails. Re-run planted-break checks after any change to the check itself.
- **Controls stay put when a setting changes.** Symptom: switching a quality option moved every button sideways. Cause: the sheet layout was decided together with a "takes effect next time" note, so the note flipped the plan. Fix: decide the plan without notes; keep the note inside its card; hide with Visibility, not Display (so the space stays reserved). Check: a test that toggles every setting and asserts no control moved.
- **An empty state still draws its dialogs.** Symptom: with nothing in a list, "Add" shows no dialog. Cause: the screen function returned early for the empty case, before the overlay was drawn. Class: an early return for the empty case skips everything after it. Check: steps for every screen that starts empty and open each Add dialog.
- **Toasts never cover controls.** Make toast placement automatic and include toasts in the overlap check.
- **Clocks follow one convention everywhere.** Pick 12-hour or 24-hour once, use one helper for every time on screen, and grep for time formats that bypass it.
- **A cut line in a shrinking row must still read.** Truncating text inside a row that shrinks can leave just "K...". Rows that shrink get a minimum width or wrap.
- **A requested feature is tracked until it ships.** Every ask goes into a test list with an owner; a round is not done while any line is open. Features that were asked for once and missed are remembered by users.
- **Words scale with the window.** If text scales faster than the layout (for example 1.2x at 1280x720), fit checks must run on the real scaled size.
- **A removal applies to every screen at once, and stays removed.** If a string or element is removed from one screen, it must go from all of them. Check: after a removal, grep the project for the removed string and screenshot every screen that had it.
- **Choices that cannot be used right now disappear; they are not greyed out** (in a game menu with many modes, this keeps each mode's menu short). Use one helper on the shared base that keeps a button visible only while enabled, so probes on `.disabled` still work. Exception: increment/decrement keys stay lit and a press at the end of the range is a visible no-op.
- **Name the resource on every change.** "Takes away 20" or "gives 20" must say what: life, health, money. Grep UI strings for bare signed numbers.
- **Every readout of a value follows the value.** If a value shows in two places (a board and a bar), both must update when it changes. Readouts listen to the change signal instead of copying the value once.
- **The HUD never covers the opponent's face, the cards or the hands.** Use flanking bar panels, and add a probe that unprojects the important head or card boxes at several resolutions and requires a few pixels of daylight. Trap: rigs at different scales need offsets that use the skeleton's world scale.
- **A panel that changes its minimum size re-judges its layout when it settles.** A rules card that runs off the right edge after a resize needs explicit offsets and staged tightening when it would not fit. Add a layout probe for it.
- **Dev tools never sit on top of game UI.** Keep debug overlays out of the shop, inventory and confirm buttons, and never open a dev menu while another menu owns the input.
- **A port does not add screens or rows the original lacks.** Porting a UI to another engine should reproduce the original's rows and flows; extra rows (for example a "saved runs" row) are removed.

## Defaults that make most screens better
- **No tap-to-play gimmicks that need a hint line.** An effect that works as the cursor moves needs no instruction; "Tap the sign to cycle the lights" plus a hint reads worse than no effect.
- **Few colours per block.** A heading block using orange, yellow and blue together looks busy. Use one or two.
- **A page about a game uses that game's real look.** A made-up pixel scene that only hints at the game reads as off. Default: the game's own blocks, characters, icons and lettering style, unless the brief asks for something else.
- **Ambient scenes follow real time, no manual control.** A "Skip time" button that cycles the sky is unneeded; the time should follow the real clock.
- **Say each fact once.** If a banner says "Open from 6 PM. Starts at 7 PM.", the next heading must not repeat it. If a fact is already on screen, the next section says something new or nothing.
- **Give visitors something to play with, when it fits the subject.** A cursor-driven effect (a glow or particles that follow the mouse) gives people something to do while scrolling.
- **Background effects never draw lines or labels behind reading text.** The effect fades out or stays dim behind text blocks, and never draws text of its own under text.
- **No scroll snapping between sections.** Plain free scroll; no `scroll-snap-type` on the page. Snapping reads as the page grabbing control.
- **Footer stays plain and useful.** The key date or action, the main button, back to top; no themed sign-off line.
- **Cut info the visitor does not need to act.** Every section and line must help the visitor do the page's one job: skip "how the song was written" sections, detail lists and helper lines under a button.
- **Each site gets its own motion, picked to fit that site.** One liked effect on one site is never a default for others. Choose the motion from what the site is (a running club moves like running, a neon sign flickers) and treat motion like fonts and colours: unique per site.
- **Selected states do not flood the whole box with the accent.** Mark the selection with a border, a small fill or the text colour, so the accent stays an accent.
- **Readable first, effect on scroll.** A hero effect starts in its clean, readable state and comes apart as you scroll away, never the other way round (for example a name that loads as misregistered ink layers and slides into register would be unreadable at first).
- **Scroll text effects: light and consistent, or none.** At most one subtle text effect per page; never pin a section to play it, and never run it in reverse on the next section.
- **Design from the message, not the person.** The look is chosen for what the site says and colours that work together; the person's story (job, hobbies) stays in the copy. See [[distinctive-design]].
- **"Redesign" means start over.** New layout, new way of showing each section, new motion; nothing carried over except the content.
- **Website, not app.** Info and personal sites are a vertical page scroll; no bento grids, dashboards or panel grids unless asked.
- **Story scroll for personal sites.** For about-me sites: a large name first, then one short idea per screen with scroll-driven moments. Avoid a sticky index column with a blank side.
- **One direction at a time.** Show one design direction per round, built from the last feedback.
- **No animated scroll cue, no top progress bar.** Both read as AI-template tells; leave them out unless asked.
- **No top bar title that repeats the product name.** Navigation small at top left (a few short labels); minimize, full screen, close at top right.
- **One layout for every room or section of an app:** a left bar of what it holds, a small Back, the name small. Left bar rows are one size and only the picked one is lit.
- **Only show what the person has.** No empty buttons, one primary key per screen, say only what is not normal, no "Live" tag, no emoji, ASCII strings.
- **Everything shown really works and can be edited.** Do not add anything impossible.
- **Diagnostics are configurable;** the person picks what to watch.
- **Under-construction screens are a bug.** No placeholder ships.
- **Games: the game is the focus, not the UI.** A thin top-edge row (about 1.6 % idle coverage), compact drop-downs and detail only on the focused row beat a large HUD.
- **In-game betting, health and item use must be intuitive**, copied from how other games do it. Make it obvious which cards or items are the player's and which are the opponent's.
- **No 3D button console on a table:** verbs live on a screen row.
- **No title, dealer name or stake header over a table;** reading the table is the game.

## Still-open issue types to look for
- A toast touching a key; name plates touching rims at narrow widths.
- A "Show all" control that appears only above a threshold.
- Tab order that does not follow the layout at narrow widths.
- A table HUD that has not been seen in the real game, only in tests.

## Related
- [[scenarios-and-states]] — empty, loading and error states
- [[lt-spacing-and-type-checklist]] — fit and spacing checks
- [[lt-page-and-screen-layouts]] — screen layout patterns
- [[responsiveness-and-latency]] — input answers at once
- [[game-menus-and-hud]] — menus and settings in games
- [[distinctive-design]] — design from the message, not the person
