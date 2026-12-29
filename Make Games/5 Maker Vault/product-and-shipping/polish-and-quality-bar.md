---
description: 'What makes software feel premium and trustworthy and how much polish is worth it: Kano basics vs delighters, details users notice first (latency, state, empty/error states, alignment), the 80/20 of polish, a ship bar checklist. Read when deciding how much to polish, judging "is this good enough to ship", or prioritizing fit-and-finish work.'
tags: [product-and-shipping]
updated: 2026-12-03
---
# Polish and quality bar

Polish is not decoration; it is the sum of "nothing made me doubt this". A sensible order of impact for tools and games: speed and responsiveness, then stability and state, then visual consistency, then delight.

## How-to
1. **Use Kano to place the work** (Noriaki Kano et al., 1984):
   - Must-be: expected; absence angers, presence earns nothing. (App opens fast, saves state, does not crash, installer works, mod does not corrupt a world.)
   - One-dimensional: more is better (speed, features that match the job, audio quality).
   - Attractive (delighters): unexpected; absence unnoticed, presence delights (a lovely first-run, a tiny animation, an easter egg).
   - Indifferent / reverse: skip or remove (a setting nobody uses, clutter).
   Fix all must-be first, then be strong on the one or two one-dimensional axes that define the product, then add one or two delighters. Delighters become expected over time (a feature can drift attractive to one-dimensional to must-be), so last year's wow is today's baseline.
2. **The details people notice first** (in rough order):
   - Latency: feedback within a frame of input; whole response about 0.1 s feels instant, about 1 s keeps flow, about 10 s loses attention (Nielsen response-time limits). Detail in [[responsiveness-and-latency]].
   - State: remembers window, settings, last project; restores exactly ([[safe-persistence]]).
   - Honest states: empty, loading, error with next step ([[scenarios-and-states]]).
   - Alignment, consistent spacing/radius/icon set, readable contrast (WCAG 4.5:1 text).
   - Sound and motion that match the product's identity ([[feel-vocabulary]], [[motion-and-timing]], [[game-feel]]).
   - Names, copy and icons: a real name, app icon, taskbar/tray icon, window title, version string.
3. **The aesthetic-usability effect** (NN/g): attractive designs are perceived as more usable and forgiven for small problems, but real problems still sink you. Polish buys goodwill; it does not fix broken flows.
4. **80/20 of polish.** Spend the first 20% of polish time on: the first 60 seconds (install, first run, first success), the one screen used most, and the worst jank on the main path. Leave long-tail screens for later. Screenshots of the exact build catch more than reading code.
5. **A ship bar checklist** (adapt per project; is a done-when for polish):
   - Cold start feels fast; no frozen UI; no console windows popping up.
   - Quit and relaunch restores state; crash leaves data intact.
   - Every interactive element has hover, pressed, disabled and keyboard focus.
   - Empty, error and first-run states are written, not default.
   - Uninstall or removal leaves no mess; a real icon and name.
   - One consistent visual system; no stray default controls.
   - Another person ran it on a different machine/profile.
6. **Test one per shared component**, not every control ; then one full pass at the end.
7. **Time-box polish** as a scope item with its own appetite ([[finishing-solo-projects]]).

## Examples
- Desktop app: users forgive a plain look but not a 3-second cold start; spend polish on startup and state first ([[desktop-startup-speed]]).
- Plugin: must-be = no clicks, preset recall, sample-rate safety; delighter = smooth meters and a considered UI ([[juce-plugin-editor-ui-performance]]).
- Game: must-be = no input lag, readable HUD; delighter = hit-stop, sound layering ([[game-feel]]).
- Mod page: must-be = clear install steps and versions; delighter = a tight trailer clip ([[mod-and-game-pages]]).

## Gotchas
- Polishing an unvalidated idea wastes the polish; prove the core first ([[scoping-and-mvp-triage]]).
- "Premium" from effects (blur, glow, gradients) often costs frames and latency; if responsiveness comes first, cut the effect, not the speed.
- Delighters cost maintenance. Pick few, make them cheap.
- The Kano questionnaire needs real respondents; solo, use it as a thinking tool, not data.
- Do not confuse "I fixed the code" with "it looks and runs right"; verify in the real build.

## Related
- [[feel-vocabulary]] — plain feel words to concrete moves
- [[responsiveness-and-latency]] — numbers for speed
- [[finishing-solo-projects]] — time-boxing the last 10%
- [[knowing-what-people-want]] — which features are must-be for a given user
- [[game-feel]] — juice for games
- [[scenarios-and-states]] — empty, error and loading states as polish
- [[lt-spacing-and-type-checklist]] — the spacing and type review pass

## Sources
- Kano model overview (Kano, Seraku, Takahashi, Tsuji 1984): https://en.wikipedia.org/wiki/Kano_model (checked 2026-12-03)
- NN/g, response times 0.1/1/10 s and aesthetic-usability effect: https://www.nngroup.com/articles/response-times-3-important-limits/ and https://www.nngroup.com/articles/aesthetic-usability-effect/ (cited from the vault's [[responsiveness-and-latency]] / [[feel-vocabulary]]; not re-fetched)
- WCAG 2.2 contrast: https://www.w3.org/TR/WCAG22/
