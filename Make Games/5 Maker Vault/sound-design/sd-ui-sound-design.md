---
description: 'What makes UI sounds feel premium versus cheap: length, attack, pitch families, consistency per app, volume, bus and mute control, with a cue list and test routine for desktop apps and game menus. Read before adding sound to any button, menu, toast or HUD.'
tags: [sound-design, ui, desktop-apps, menus]
updated: 2026-12-03
---
# UI sound design

UI sounds repeat hundreds of times a session. The goal is a quiet, tidy confirmation, not a show. Visual side: [[game-menus-and-hud]], [[motion-and-timing]]. Feedback timing: [[responsiveness-and-latency]].

## Recommendations
- Aim for instant feedback; a click sound must fire on press, same frame as the visual, with no audio-thread blocking ([[responsiveness-and-latency]], [[juce-audio-thread-realtime-rules]]).
- Each app has its own identity; its sound family should match its look, not be a shared default pack.
- Desktop apps: sound off by default or very quiet, with a setting. Games: UI on its own bus with its own slider.

## How-to / examples

### Premium versus cheap [secondary, vendor and practitioner guides]
| Premium | Cheap |
|---|---|
| One tonal family, one root note or key across all cues | Random pack of unrelated beeps |
| Under 300 ms; clicks 30 to 150 ms; notifications up to about 500 ms | Long tails that overlap on fast clicks |
| Soft attack, short decay, clean ends | Sharp harsh attack, clipped or clicky tails |
| Matched perceived loudness across the set | One cue much louder than the rest |
| Quiet relative to content | Competes with music or voice |
| Sound matches motion speed and feel | Sound and animation disagree |

### Pitch and meaning
- Rising consonant intervals (major third, perfect fifth up) read as positive; falling or dissonant reads as negative [secondary].
- Click: one neutral blip. Confirm: two notes rising. Error: lower, falling or slightly detuned. Notification: 2 or 3 note motif. Hover: quieter, shorter, same family; not covered by the source, so by taste.
- Make different menu types distinguishable (main menu versus inventory versus settings) while staying in one family [secondary, Audiokinetic UI series].

### Building the family
1. Pick one synth patch (Vital or any soft pluck, sine plus a touch of noise for texture) and one key.
2. Make cues by changing only pitch and envelope [secondary].
3. High-pass near 120 Hz, tame harsh peaks around 2 to 5 kHz [secondary].
4. A subtle organic layer (a soft finger tap, wood tick) under the synth adds a premium, tactile feel [secondary]. Short reverb is optional; sources disagree, so decide by ear and use the same one on all cues.
5. Normalize by perceived loudness, not by peak. Export WAV 44.1 or 48 kHz, mono, trimmed to the first transient [secondary, Violet Recording].
- Unity, Godot, Roblox formats: [[sd-game-implementation]].

### Cue list to cover
Hover, press, release, toggle on/off, slider tick (limit rate), open and close panel, tab switch, confirm, cancel/back, error, warning, success, notification, drag pick-up and drop, purchase, level-up (rare, can be bigger).

### Rate control
- Slider ticks and scrolling lists: play at most every 40 to 60 ms and group by position [est].
- Repeated clicks: stop the previous voice or cap voices at 2.
- Hover sounds on dense menus tire fast. Many designers skip hover on lists and keep it for primary buttons [est].

### Test routine
- Flick through the busiest menu fast and remove any cue that grabs attention [secondary, Bugnet].
- Audition on cheap laptop speakers and phone, in mono, at low and normal volume [secondary].
- Listen with game music playing; the cue should tuck in, not jump out.
- Run with the sound off: the UI must still work (visual and haptic feedback; [[game-onboarding-and-accessibility]]).

## Gotchas
- Material Design's sound guidance page was fetched but showed only headings (when to use sound, volume, duration); no numbers taken from it.
- Sound on every hover in a desktop tool becomes annoying in a work session.
- Latency: loading a clip on first click delays it. Preload or keep a warm player ([[sd-game-implementation]]).
- No unlicensed packs in a shipped app ([[free-game-assets]]).

## Related
- [[sd-game-sfx-recipes]] — click, confirm, error recipes in short
- [[sd-fundamentals]] — layering and variation
- [[game-menus-and-hud]] — menu and HUD design
- [[responsiveness-and-latency]] — input feedback timing
- [[multisensory-feedback-and-haptics]] — sound plus visual rules
- [[game-onboarding-and-accessibility]] — never rely on sound alone
- [[ui-ux-lessons]] — general UI lessons

## Sources
- https://violetrecording.com/how-to-design-ui-sounds/ — durations, intervals, export (checked 2026-12-03)
- https://m2.material.io/design/sound/applying-sound-to-ui.html — headings only (checked 2026-12-03)
- https://www.audiokinetic.com/en/blog/approaching-ui-audio-ui-design-perspective-1 — structure of UI audio (search summary; fetch 403, 2026-12-03)
- https://bugnet.io/blog/ui-sound-design-for-indie-games — one family, own bus, stress test (search summary, 2026-12-03)
- https://gamedev.net/news/5816/ — GDC 2025 UI audio talk summary (search result, not read, 2026-12-03)
