---
description: 'Lookup table: how game UI should feel per genre (horror, tabletop/casino, roguelike, FPS, RPG, strategy, platformer, fighting, party, Roblox, cozy, idle, puzzle) with HUD density, diegetic choice, info priority, juice level, pitfalls and reference games. Read first when starting any game UI.'
tags: [ui-ux]
updated: 2026-12-03
---
# Game UI by genre

Tags: **[src]** = in a page I read; **[snip]** = only in a search snippet or secondary summary; **[rule]** = rule of thumb / my judgment. Numbers for text size, touch targets and settings live in [[game-menus-and-hud]]; teaching and accessibility in [[game-onboarding-and-accessibility]]. Feedback recipes (hit-stop, shake, easing) are in [[game-feel]]; the dark low-fi 3D look is in [[moody-3d-look-godot]]; Roblox scaling and thumb zones in [[ui-and-feel]]. Related general notes: [[software-by-type]], [[motion-and-timing]], [[feel-vocabulary]].

## Recommendations
- Pick the **diegetic level first** (the interface lives in the world, e.g. a paper on a table, vs overlay HUD), then the density. Diegetic buys mood, costs efficiency: Giant Bomb's Dead Space UI analysis argues diegetic UI is hard or impossible to make as efficient as non-diegetic **[snip]**. Use diegetic for 1-4 always-needed values; put everything else in a pause/menu layer.
- Rank information in three tiers before drawing anything: **always visible** (the thing that kills or ends you), **on demand** (hold a key / hover), **menu only**. Slay the Spire's whole design hinges on showing enemy intent with exact damage numbers above each enemy **[snip]**.
- Juice level follows how often the event happens: frequent actions get small, short feedback; rare payoffs get big feedback. Balatro stacks sound, number tick-up, per-card/joker pop and flame on the multiplier for scoring **[src: GMTK article]**, but that is the one moment the game is about.
- Every game keeps a **readable layer** the player can switch the flourish off for (screen shake, CRT/scanlines, wobble). Balatro lets you turn off screenshake and the CRT filter **[snip, TechRadar]**.

## Lookup table
| Genre | HUD density | Diegetic vs overlay | Info priority (top first) | Juice | Menu style | Pitfalls | Reference + why |
|---|---|---|---|---|---|---|---|
| Horror / atmospheric | Minimal, often zero | Diegetic or hidden; show state only when it changes | Danger cues (sound, light), then resource that is scarce (ammo, battery), health last | Low, slow, heavy; sound carries it | Sparse, in-fiction (paper, terminal) | Overlay bars kill dread; tiny dark text unreadable on dark art; no readable-text fallback | **Dead Space:** health bar on the suit's spine, inventory/map as holograms in world (Visceral UI lead Dino Ignacio, GDC 2013) **[snip]**. **Buckshot Roulette:** buttons, paper, touchscreens are physical objects (reviewer reading, not a dev quote) **[snip]**. |
| Tabletop / card / casino | Low: board is the UI | Diegetic table + dealer objects; numbers as props or big overlays | Current stakes (HP/bet/score), what each option does, turn owner, then history | High on payoff, quiet between turns | Menu is also a table object; or minimal clean screen | Hidden math (no score preview) pushes players to spreadsheets; slow animations with no speed-up; cards with tiny rule text | **Balatro:** per-card and per-joker score tally, rising sound, flaming multiplier **[src]**; but no pre-play score preview is called out as a flaw in the GMTK piece **[src]**; deck view was added after testers counted cards by hand **[src]**. **Inscryption / Buckshot:** one fixed camera, the table is the whole interface (Klubnika cited Inscryption's creator as a big influence **[snip]**). |
| Roguelike / roguelite | Medium-high; run state always visible | Overlay | Next threat (telegraphs), resources, build (relics/jokers/perks), map position | Medium; must stay fast across 100s of runs | Run-start choices, in-run pause with full build list | Can't see own build; animations that can't be skipped; meta-menu buried; run info lost on pause | **Slay the Spire:** intent icons above enemies, exact damage shown, deterministic enemy so randomness lives in your draw **[snip]**; intent was added after hundreds of hours of Early Access testing **[snip]**. |
| FPS / shooter | Low-medium, edges of screen | Overlay; crosshair centre | Crosshair + hit confirm, ammo, health, objective/minimap, killfeed last | Medium: hitmarker sound/flash instant; shake/recoil tunable | Fast: Play, loadout, settings at 1-2 clicks | HUD blocking centre; hit feedback delayed; no FOV slider; low-contrast crosshair on bright maps | **Counter-Strike / Overwatch:** cited by Game Accessibility Guidelines for remapping **[src]**. Crosshair colour/design choice is a GAG intermediate item **[src]**. |
| RPG / inventory-heavy | Medium; compact bars + hotbar | Overlay; world prompts diegetic-ish | Health/resource, active quest, hotbar, then compare-stats in menus | Low in menus, medium on loot/level-up | Dense tabbed screens: grid inventory, tooltips, compare | Slow list navigation; no sort/filter; comparing items needs 3 clicks; text too small on TV/Deck | Compare pattern: show the stat delta (green/red arrow + value) on hover/focus **[rule]**. |
| Strategy / RTS / 4X | High, panel-based | Overlay | Resources (top bar), selection + orders (bottom), minimap, alerts | Low; clarity beats flash | Many nested panels, tooltips with tooltips | Info overload; tiny hit areas; no hotkeys; alerts that scroll away | Rule: every panel action has a hotkey shown in the tooltip, and alerts are clickable-to-jump **[rule]**. |
| Platformer / action | Very low | Overlay, corners | Lives/health, collectible count, then nothing | High and tight: squash/stretch, particles, instant sound | Level select / world map as game space | HUD over the play area; death-to-retry slower than ~1s feels bad **[rule]**; hold-to-X input with no toggle | **Celeste:** Assist Mode (game speed, invincibility, infinite stamina) lets players tune rules **[snip]**. See [[game-feel]] for coyote/buffer. |
| Fighting | Medium, symmetrical | Overlay | Health bars, timer, meter, then input display (training) | Very high on hits (hit-stop, flash) | Mode list; training mode with frame data/inputs | Input delay in menus; no remap; unreadable combo counters | Remapping is an explicit GAG basic item; Street Fighter IV cited as best practice **[src]**. |
| Party / social multiplayer (browser, Jackbox-style) | Low on shared screen, big text | Overlay, designed for a TV across a room | Whose turn, the question/prompt, timer, scores; phone shows only the player's action | Medium-high, playful, sound-led | Join code front and centre; no accounts | Small text on shared screen; typing-heavy phone UI; needing install; long lobbies | **Jackbox:** phone controller offers only a small set of inputs (draw, pick from few buttons, type); a UX hire champions the phone side; aims at broad audience incl. parents **[snip, Built In]**. Check text vs [[game-menus-and-hud]] TV sizes. |
| Roblox experiences | Medium; mobile-first | Overlay | Currency, objective, shop button, then social | High on rewards, short; kids read icons before text | Big icon buttons, shop popups, daily rewards | Controls in thumbstick/jump corners; text-heavy popups; no gamepad focus; hit areas <44 | See [[ui-and-feel]] for safe zones and constraints; [[monetization-and-retention]] for shop flow. Touch minimums from Apple HIG below. |
| Cozy / sim | Low, soft | Overlay but in-world styled | Tool/hotbar, time/energy, task, then stats | Gentle: bounce, soft sound, no punishment flashes | Rounded, inventory as pretty grid | Alarmist reds/shake; hidden systems; timers that punish | **[rule]** Keep colour warm and failure states soft; a "calm" option beats harsh alerts. |
| Idle / incremental | High but orderly | Overlay | Main number, rate per second, next purchase + cost, prestige | Numbers ticking, pops on purchase | Tabs + big buy buttons | Number formatting (use K/M/B or scientific toggle); tiny buy buttons; offline gains hidden | **[rule]** Always show "cost / next gain" on the buy button itself; one-click buy-max option. |
| Puzzle | Very low | In-board | Board state, move count/goal, undo | Satisfying on solve, quiet during thinking | Level grid, 1-tap restart | Colour-only distinction; no undo; timers that rush a thinking game | Puzzle Retreat: interactive tutorial and symbol+colour combo cited by GAG **[src]**. |

## How-to / examples
**Choosing diegetic vs overlay (decision):**
1. Does the player need this value in under 0.5 s while under pressure? Yes -> overlay or a very large diegetic element (Dead Space's spine bar works because it is large and on the player model **[snip]**).
2. Is mood the product (horror, casino, noir)? Yes -> diegetic for 1-3 values, menus as props.
3. Does the player read paragraphs or compare numbers? Yes -> a non-diegetic panel; keep the world pretty behind a dim layer.

**Hybrid for casino/tabletop games:** table objects for state (chips, shells, cards), one clean overlay row for numbers that must be exact (money, stake, odds), and a pause menu styled as a prop. Always provide a text/numeric readout for anything shown only as an object, since Balatro's missing preview is the cautionary example **[src]**.

**Telegraph pattern (roguelike, card, strategy):** icon + number above the threat, same position every time, color/shape both distinct (never colour alone, see [[game-onboarding-and-accessibility]]).

## Gotchas
- A genre row is a default, not a law. If the project's Design Identity says otherwise, the project wins.
- "Diegetic = always better" is false: players abandoned most diegetic HUDs after Dead Space for efficiency reasons **[snip]**.
- Juice stacked on frequent events becomes noise after ~100 repeats; make big effects scale with rarity **[rule]**. Offer speed-up for repeated animations.
- Browser party games: verify at TV distance and with the lowest-end phone, not just the dev monitor.
- Everything tagged [snip] came from search results I could not open in full; confirm before quoting it as fact.

## Related
- [[moody-game-art]] — art rules for horror and casino UI
- [[style-catalog]] — PSX, pixel and terminal styles per genre
- [[reference-libraries]] — game UI reference sites
- [[genre-horror]] — what makes horror tick before picking its HUD
- [[genre-casino-gambling-themed]] — the casino genre behind the tabletop row
- [[genre-roguelike]] — run loop behind the run-state HUD row
- [[genre-shooter]] — shooter design behind the FPS row
- [[genre-rpg-progression]] — progression design behind the inventory-heavy row
- [[genre-fighting-platform-fighter]] — fighting-game design behind the symmetrical HUD row
- [[genre-social-deduction-party]] — party-game design behind the social row
- [[genre-cozy-farming-life-sim]] — cozy design behind the soft in-world HUD row
- [[genre-idle-incremental]] — idle math behind the number-heavy HUD row

## Sources
- GMTK, Balatro's cursed design problem: https://gmtk.substack.com/p/balatros-cursed-design-problem (read)
- Godot showcase on s.p.l.i.t (Klubnika, diegetic typed prompts in-world): https://godotengine.org/article/godot-showcase-buckshot-roulette/ (read)
- Game Accessibility Guidelines basic/intermediate lists and item pages: https://gameaccessibilityguidelines.com/basic/ , /intermediate/ (read)
- Search-snippet only (not opened): TechRadar Balatro review; Mobidictum Buckshot Roulette interview; Built In Jackbox article https://builtin.com/media-gaming/jackbox-games-design-party-pack ; Dead Space UI coverage (Game Developer "Designing Dead Space's immersive UI", Giant Bomb Markers series); Slay the Spire intent coverage (Ars Technica interview summary).
- Not accessible: Game UI Database (gameuidatabase.com returned 403 to my fetch; use it manually for screenshot reference per genre and screen type).
