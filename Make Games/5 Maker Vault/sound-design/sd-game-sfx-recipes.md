---
description: 'Concrete recipes for common game sounds: UI click/hover/confirm/error, coins and rewards, jumps and landings, hits and impacts, explosions, magic, casino sounds (chips, cards, slots, wins) and horror stingers, with FL Studio synth steps and free generators (jsfxr, Bfxr, ChipTone). Read when you need to make a specific sound now.'
tags: [sound-design, sfx, recipes, fl-studio, casino, horror]
updated: 2026-12-03
---
# Game SFX recipes

Layers and theory: [[sd-fundamentals]]. UI sounds in depth: [[sd-ui-sound-design]]. Free sound libraries: [[free-game-assets]].

## Recommendations
- Prefer CC0 files (Kenney, Freesound CC0) and log each source and license in an ASSETS file. Generate or layer instead of shipping a raw download when the sound is a hero sound (the win, the jump scare).
- The casino recipes below suit a casino-style card or slot game.

## Tools
| Tool | Use | Notes |
|---|---|---|
| jsfxr, https://sfxr.me | Instant retro blips, coins, jumps, hits | Port of sfxr; Unlicense code; presets pickupCoin, laserShoot, explosion, powerUp, hitHurt, jump, blipSelect [src, GitHub]. Export WAV or share a code string. |
| Bfxr, ChipTone | Same idea with more control | Not checked this round (not fetched). Output license of generated sounds: not checked. |
| Vital (wavetable synth) | Tones, sweeps, sub drops, UI chimes | The Vital page lists paid bundles; a free tier is commonly reported but was not confirmed ([[free-audio-plugins-and-samples]]). |
| Serum | Same | Ownership not checked. |
| FL Studio stock (Fruity Parametric EQ 2, Maximus, Fruity Reverb 2, Fruity Delay, Distructor, Gross Beat) | Shaping | Which are installed not checked. Use what you have ([[fl-studio-workflow]]). |
| Freesound CC0 | Source layers | Check license per file. |

Generator sounds are a start: edit in the DAW (trim, EQ, add a layer) so the game does not sound like every other sfxr game.

## Recipes

### UI click, hover, confirm, error
Short, dry, quiet. Detail and tuning in [[sd-ui-sound-design]].
- Click: 30 to 150 ms, one blip [secondary]. Vital sine or soft pluck, fast attack, short decay; high-pass near 120 Hz.
- Hover: quieter and shorter than click, a soft tick at the same pitch family. Fires often; keep it faint.
- Confirm: two notes rising (major third or fifth) [secondary].
- Error: lower, falling or slightly detuned tone, plus a dull thud. Not a harsh buzzer.

### Coin, pickup, reward
- jsfxr pickupCoin as base. Better: two short bright notes a fifth apart (for example C6 then G6), pluck or bell, 150 to 300 ms, tiny reverb. Rising pitch says "good".
- Collect streaks: raise pitch one step per pickup in a chain, reset after a pause. Cap the step so it stays musical.
- Big reward: add a sparkle sweep (filtered noise rising) and a low soft thump so it has weight.

### Jump and landing
- Jump: short upward pitch glide (sine or square, 80 to 150 ms) or a cloth whoosh plus a small grunt. Keep quiet; it fires constantly.
- Land: thud body per surface plus a footstep layer. Scale volume and body pitch with fall height (small drop: soft, big drop: add sub and dust noise).

### Hits and impacts
- Sub sine with pitch falling over about 200 to 400 ms to 30 to 60 Hz, body (kick, slam, pitched-down door), bright transient, align all three [secondary, Violet Recording].
- Saturate body and transient so they carry on small speakers; light bus compression to glue, not squash.
- Game length: a few hundred ms, trim the body, keep the transient crisp, less sub so it does not mask footsteps and voice.
- Hurt/bad: add a short dissonant element or a low voice grunt. Good-hit: add a bright ring.

### Explosion
- Layers: initial crack (transient), mid boom (body), low rumble tail (long, filtered noise, low-pass sweeping down), debris rain (small noise grains after the hit), optional sub.
- Tail 1 to 3 s for a hero explosion; for repeated ones keep it short and let the engine add reverb.
- A short silence or duck of other sounds for 100 to 200 ms right before the boom makes it bigger [est, common mixing practice; not sourced].

### Magic
- Pick the element's noise color: fire is crackly mid noise, ice is bright glassy high partials, dark is low pitched with slow filter movement.
- Build: rising swell (noise through a filter sweep up, 300 to 600 ms), release: tonal hit or chime, tail: shimmer (reverb on a bright layer). Chorus or phaser on a held tone gives "energy".
- Reverse a reverb tail and put it before the hit as the charge-up [secondary, Native Instruments].

### Casino: chips, cards, slots, wins
No designer breakdown of slot audio was found; marketplace packs show the categories [secondary]. Structure to copy:
- Chips: record or find short ceramic clacks; layer 2 to 4 clacks a few ms apart for a stack, one clack for a single chip. Pitch 0.9 to 1.1 random. A heavy stack move is the same plus a low thud.
- Cards: card slide is a soft paper swish (noise through a band-pass), card land is a dull tap. Shuffle: a riffle is many fast ticks; fire it only when a shuffle shows on screen ([[gl-audio-lessons]]).
- Dice: tumble loop of small knocks, final bounce, settle tick.
- Slot reels: spin loop (mechanical whir plus ticks), per-reel stop thunk, anticipation riser on the last reel when a win is possible.
- Wins in tiers: packs split win 1, 2, 3, big win, jackpot [secondary]. Small win: short chime and coin ticks; big win: rising tune, coin shower loop, rollup counter that ticks while the number climbs. Scale length and layers with the payout.
- Loss: soft low down-step or silence. Do not punish with a loud buzzer; it fires often and wears the player out.
- Keep casino hall ambience on its own bus so table sounds read clearly ([[sd-ambience-and-atmosphere]]).

### Horror stinger and jump scare
No single published recipe was found; this is a synthesis of several sources [secondary].
- A quiet or near-silent gap first. Silence makes the hit land.
- Reverse a reverb swell that ends on the attack.
- Attack on the exact frame the scare appears; a few frames off loses it [secondary, Morphic].
- Layers: low brass or low drone stab, sub thump (felt in the chest), a dissonant high shriek or strings, short tail.
- Vary stingers so the player cannot time the next one. Use sparingly; overuse kills it.
- Subtle fear is often better: a faint noise that may or may not be real ([[sd-ambience-and-atmosphere]]).

## Gotchas
- A coin sound at full volume 50 times a second becomes noise. Add per-sound cooldown and a voice cap ([[sd-game-implementation]]).
- Retro generators clip easily; lower gain before exporting.
- Free ElevenLabs output may not be shippable ([[aic-music-and-audio]]); check the plan.

## Related
- [[sd-fundamentals]] — layering rules behind each recipe
- [[sd-ui-sound-design]] — UI family and tuning
- [[sd-foley-and-recording]] — real source layers
- [[sd-game-implementation]] — play them without spam
- [[free-game-assets]] — CC0 sources and license rules
- [[free-audio-plugins-and-samples]] — free synths and samples
- [[gl-audio-lessons]] — past game-audio bugs and fixes

## Sources
- https://github.com/chr15m/jsfxr — presets, license, export (checked 2026-12-03)
- https://violetrecording.com/how-to-make-impact-sounds/ — impact recipe numbers (checked 2026-12-03)
- https://violetrecording.com/how-to-design-ui-sounds/ — UI durations and pitch intervals (checked 2026-12-03)
- https://fusehive.itch.io/universal-slots-sound-effects-library-modern-online-slot-game-sounds-win-tunes — slot sound categories (search result only, checked 2026-12-03)
- https://www.native-instruments.com/blogs/blog/scary-sound-effects — reverse reverb in horror (search summary, checked 2026-12-03)
- https://morphic.com/resources/sounds/horror-stinger-sound-effects — attack on the scare frame, low brass (search summary, checked 2026-12-03)
