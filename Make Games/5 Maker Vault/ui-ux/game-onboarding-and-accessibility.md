---
description: 'Teaching a game without text walls (first minute, contextual prompts, per-genre tutorial patterns), difficulty/assist options, and the Game Accessibility Guidelines items most worth doing for a solo dev (subtitles, remap, colourblind, flash/motion toggles, hold-to-toggle) with sources. Read when designing a tutorial, difficulty options or a settings/accessibility page.'
tags: [ui-ux]
updated: 2026-12-03
---
# Game onboarding and accessibility

Tags: **[src]** = in a page I read; **[snip]** = search snippet only; **[rule]** = rule of thumb. Where the options live: [[game-menus-and-hud]]. Genre-specific feel: [[game-ui-by-genre]]. Feel/juice toggles: [[game-feel]].

## Recommendations
- **Teach by doing.** Interactive tutorials beat instruction screens: practicing in play puts less strain on memory than recalling instructions later (GAG basic) **[src]**. Go further and teach inside the first level via contextual help.
- **First minute:** the player does the core verb within ~30-60 s, with no text wall. The target is a rule of thumb **[rule]**; GAG backs the direction: let the game start without navigating several menu levels **[src]**.
- **One new thing at a time, prompt at the point of need**, shown with the active input glyph, dismissed by performing the action. Provide a way to re-read controls and the current objective during play (GAG intermediate) **[src]**.
- **Never convey instructions by text alone**; pair with visuals or speech (GAG intermediate) **[src]**. Use simple, clear language (GAG basic) **[src]**. Let players advance text at their own pace (GAG basic) **[src]**; no auto-advancing timed text.
- **Practice without failure:** a sandbox/practice room or training mode (GAG intermediate) **[src]**.
- **Always skippable and re-viewable** from a Help/How to play entry **[rule]**.
- Save accessibility choices at first launch: GAG says to remember all settings **[src]**. A first-launch prompt offering "Subtitles / Text size / Colour mode" costs one screen and catches the people who bounce.

## Tutorial patterns per genre
| Genre | Pattern | Example / reason |
|---|---|---|
| Card/casino/tabletop | A scripted first round with one highlighted legal action and one-line captions; reveal one mechanic (items, jokers) per round | Balatro added a deck view after testers tracked cards by hand, showing what information players need on demand **[src: GMTK]** |
| Roguelike | First run is a gentle fixed encounter; unlock mechanics via the first rewards; a glossary/hover keyword tooltips | Slay the Spire's enemy intent display teaches the loop by itself **[snip]** |
| Platformer/action | Level design teaches: a safe room with the new hazard, then a test, then a combination; text only for button names | **[rule]**; Jamestown's tutorial and first level cited by GAG **[src]** |
| FPS | Short range/shooting gallery or first mission with context prompts; sensitivity/FOV choice before the first fight | **[rule]** |
| RPG/strategy | Layered: first hour hand-held, deeper systems unlock via quest; an in-game encyclopedia for lookups | **[rule]**; GAG recommends progress summaries for long narratives **[src]** |
| Puzzle | Rules appear as the first puzzles with no text; a failed attempt shows why | Puzzle Retreat interactive tutorial cited by GAG **[src]** |
| Party / phone controller | The host screen shows a 5-10 s demo loop; phone shows one big action; no accounts or install | Jackbox keeps phone inputs to drawing, a few buttons, or typing **[snip]** |
| Terminal/typing game | Show intended actions in-world, make the goal clear before the path | Klubnika (s.p.l.i.t): early puzzles gave a goal but no path, which left players "in the dark" **[src]** |
| Roblox kids | Arrow + bright highlight + one short phrase; reward immediately | **[rule]** |

## Difficulty and assist options
- **Offer a wide choice of difficulty levels** (GAG basic) and let it change during play (GAG intermediate) **[src]**. Name levels by what changes (e.g. "More time, fewer enemies"), not by judgemental labels. Celeste's designers renamed "Cheat Mode" to Assist Mode because "cheat" sounded judgmental **[snip]**.
- **Assist menu bundle** (Celeste-style): game speed (the Celeste wiki lists 50-160%, that range is from a fan wiki **[snip]**), invincibility, infinite stamina/resource, skip a level. Game speed adjustment is a GAG basic item with Celeste, Tropico 5, SYNSO:CE as examples **[src]**.
- **Expose variables** for fine-tuning (damage taken, enemy speed, timer length) (GAG intermediate) **[src]**. Cheap in a data-driven game: each is one multiplier.
- **Adaptive/escalating assist:** Hades' God Mode starts at 20% damage resistance and adds 2% per death up to 80% (secondary guides agree on these figures; whether turning it off resets progress is disputed) **[snip]**. Pattern: invisible help that grows with failure, but visible in the menu.
- **Bypass what isn't the core mechanic** (skip a minigame/section) via settings or a skip option (GAG intermediate) **[src]**.
- Auto-aim / assisted steering as an assist mode (GAG intermediate) **[src]**.
- Don't lock achievements/ranking behind refusing assists without saying so; and for online play GAG suggests letting players opt to match with or without others using competitive-advantage assists **[src]**.

## Accessibility items worth doing first (solo dev)
Order is by value/cost. Level from GAG: **Basic** or **Intermediate**.

| # | Do this | GAG level | Concrete spec |
|---|---|---|---|
| 1 | **Remap all controls** | Basic (Motor) | Presets plus custom; show prompts from the remapped keys; system-level remap is only a safety net; remapping doesn't break console cert **[src]** |
| 2 | **Readable default text + size option** | Basic (Cognitive, Vision) | 26 px @1080p console, 18 px PC; scale to 200% (XAG 101) **[src]**; GAG cites 28 px @1080p for 10-ft UI **[src]**. See [[game-menus-and-hud]] |
| 3 | **Subtitles for important speech, clear presentation** | Basic (Hearing) | Important speech = what would significantly affect the experience without it; background plate for contrast; BBC subtitle guidelines referenced; options to customise size/colour/background and speaker identification (intermediate) and subtitles on before any sound plays (intermediate) **[src]**. Gears 5 shows a large subtitle on a semi-opaque background **[src]** |
| 4 | **High contrast text/UI vs background** | Basic (Vision) | Outline or plate under HUD text (Fenyx Immortals example) **[src]** |
| 5 | **Don't convey info by colour alone** | Basic (Vision) | Backup with text, symbol, pattern or shape, by default. Orange vs blue works for the three common colour-blindness types for two teams; add a brightness difference. Offer presets (deuteranopia, protanopia, tritanopia) plus custom if recolouring; full-screen palette filters are discouraged. Test with a simulator such as Colour Oracle **[src]** |
| 6 | **Separate volume sliders**; no info by sound alone | Basic (Hearing) | Master/music/effects/speech; visual cue for any critical audio **[src]** |
| 7 | **Avoid flicker; flash toggle** | Basic (Cognitive) | Thresholds: more than 3 flashes/s over 25% of the screen, moving patterns over 25%, static patterns over 40%; but avoid entirely rather than design to the limits. If unavoidable: warn and provide a toggle named for what it does, e.g. "screen flash effects", not "epilepsy safe" **[src]** |
| 8 | **Save all settings** | Basic (General) | **[src]** |
| 9 | **Toggle instead of hold** (sprint, aim, scope, interact-hold) | Intermediate (Motor) | Holding needs much greater motor ability than pressing; offer toggle/auto per action; some holds (auto-fire) are unavoidable **[src]** |
| 10 | **Shake/motion/background-motion toggles** | Intermediate (Cognitive, Vision) | Option to turn off or hide background movement (Civ IV strategic view, Street Fighter IV low detail, Gardens of Time) **[src]**. Screen shake and head-bob amounts as sliders **[rule]**. Camera/controller difference option exists in GAG **[src]** |
| 11 | **Game speed slider** | Basic (Motor) | **[src]** |
| 12 | **Easily readable crosshair/cursor options** | Intermediate (Vision) | Choice of colour/design **[src]** |
| 13 | **Large, well-spaced touch/virtual controls** | Basic (Motor, Vision) | 44x44 pt min for frequent controls (Apple HIG) **[src]** |
| 14 | **Haptics toggle/slider** | Basic (Motor) | **[src]** |
| 15 | **Mono/stereo toggle** | Intermediate (Hearing) | **[src]** |
| 16 | **Provide details of accessibility features in-game** | Basic (General) | Settings page list; one line each **[src]** |

Other basic items worth tracking: simple controls or a simpler alternative; all UI reachable with the same input method as gameplay; sensitivity adjustment; use of simple language; solicit accessibility feedback **[src]**. Intermediate extras: macros, rearrangeable/resizable interface, avoiding button mashing/QTEs and simultaneous drag-type inputs, stationary targets for accurate inputs, multi-device support, autosave + manual save, save thumbnails, objective reminder, contextual help **[src]**.

## Gotchas
- Subtitle numbers: the GAG page for subtitles gives no pixel/line-length figures and points to BBC guidelines; don't invent specifics, tie size to the text-size table.
- A feature flagged "Basic" is cheap for a reason: do all of them before polishing anything fancy.
- Colourblind **filters** are explicitly discouraged by GAG; fix the design (shape+colour) first **[src]**.
- Accessibility testing: simulators first; colourblind players' feedback finds extras but should not be used as validation because of the range of types **[src]**. Get at least one real player with an impairment if possible (intermediate item) **[src]**.
- Hades' exact resistance numbers and Celeste's speed range came from secondary pages; treat as examples, not specs.
- Tutorial text must also meet the text-size rules; tutorials shown at low contrast defeat themselves.

## Related
- [[monetization-and-retention]] — onboarding and D1 retention on Roblox
- [[motion-and-timing]] — reduced-motion and flash toggles
- [[color-perception-and-contrast]] — colour-blind safe cues
- [[attention-and-cognitive-load-limits]] — working-memory limits on tutorials
- [[motion-attention-and-visual-limits]] — motion-sickness and reduced-motion options
- [[playtesting-for-indies]] — watching first-time players get stuck

## Sources
- Game Accessibility Guidelines, Basic list: https://gameaccessibilityguidelines.com/basic/ ; Intermediate list: https://gameaccessibilityguidelines.com/intermediate/ (read)
- GAG pages read: /use-an-easily-readable-default-font-size/ , /provide-subtitles-for-all-important-speech/ , /allow-controls-to-be-remapped-reconfigured/ , /ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/ , /avoid-flickering-images-and-repetitive-patterns/ , /include-interactive-tutorials/ , /provide-an-option-to-turn-off-hide-background-movement/ , /avoid-provide-alternatives-to-requiring-buttons-to-be-held-down/ , /include-an-option-to-adjust-the-game-speed/ , /allow-the-game-to-be-started-without-the-need-to-navigate-through-multiple-levels-of-menus/ , /ensure-that-all-settings-are-saved-remembered/
- Xbox Accessibility Guideline 101: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101 (read)
- Apple HIG Game controls: https://developer.apple.com/design/human-interface-guidelines/game-controls (read)
- Godot showcase s.p.l.i.t: https://godotengine.org/article/godot-showcase-buckshot-roulette/ (read); GMTK Balatro article: https://gmtk.substack.com/p/balatros-cursed-design-problem (read)
- Search snippets only: Celeste Assist Mode coverage (Vice, GAG celeste-assist-mode page), Hades God Mode guides (Inverse, GamesRadar, others), Jackbox (Built In).
