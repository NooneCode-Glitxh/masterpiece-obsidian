---
description: 'Getting finished sounds into a game: variation pools and pitch ranges, voice limits and cooldowns, ducking, loudness targets (LUFS) with sources, file formats and import settings for Godot, Unity and Roblox (OGG vs WAV), and Roblox audio upload rules and limits. Read before exporting or importing any game sound.'
tags: [sound-design, implementation, loudness, godot, unity, roblox, formats]
updated: 2026-12-03
---
# Game sound implementation

The system design (buses, ducking, adaptive music) is in [[gl-audio-design]] and engine wiring in [[gl-audio-by-engine]]. This note covers export, formats, loudness and the numbers.

## Recommendations
- A sensible quality floor: working volume sliders, no clipping, no sound spam, no unlicensed ids ([[gl-audio-design]]).
- Export WAV masters of everything you make; convert per engine at the end.

## How-to / examples

### Variation pool
- 3 to 5 clips per frequent event, random pitch about 0.9 to 1.1 (plus or minus about 1.6 semitones), volume jitter 1 to 3 dB, never repeat the same clip twice in a row ([[gl-audio-design]]; forum numbers [community]).
- Godot: `AudioStreamRandomizer` ([[godot-audio]]). Unity: array plus `Random.Range` on `pitch`. Roblox: `PlaybackSpeed` jitter ([[rbx-sound-and-atmosphere]]).
- Keep pitch fixed where pitch means something (coin chain steps, UI confirm).

### Voice limits and cooldowns
- Cap simultaneous voices per sound (for example 4 for hits, 2 for coins); when over the cap, drop the oldest or quietest.
- Per-sound minimum gap of 30 to 80 ms stops a 50-hit shotgun from playing 50 voices [est, rule of thumb from [[gl-audio-design]]].
- Unity's global voice limit defaults: not checked.

### Ducking
- Music down 6 to 12 dB under voice, attack under 100 ms, release 300 to 800 ms ([[gl-audio-design]], rule of thumb).
- Duck ambience under big hits for a short moment instead of making everything louder.

### Loudness targets
Games have no single law; platform holders publish targets.
| Target | Value | Source |
|---|---|---|
| Console integrated | about -24 LUFS plus or minus 2 LU | Audiokinetic Wwise mastering guide citing PlayStation guidance [secondary] |
| Console max true peak | -1 dBTP | same |
| Console loudness range | up to 20 LU | same |
| Mobile and handheld | -18 LUFS (Audiokinetic, ITU-R BS.2434 report) or -16 LUFS (GANG IESD v03.02) | [secondary] |
| Older Sony figures | -23 / -18 LUFS | 2013 Designing Sound item [secondary] |
| Quest standalone / PC VR | -16 / -18 LUFS | Meta docs via search [secondary] |
- A commonly quoted range is "-23 to -16"; the range above is why. -24 (console) and -16 to -18 (mobile) are the current figures found. Sony's own document was not read; check the platform's dev docs before a console release.
- For a PC or Steam game (a common case) no store rule found: aim for a console-style mix around -24 to -18 LUFS short-term over a typical play minute, and check against music from other games [est]. Measure with a loudness meter on a bounce of real gameplay (Youlean Loudness Meter free; ownership not checked), not on single SFX.
- dB, LUFS math: [[math-decibels-and-log-scales]]. Do not rely on the master fader alone: keep peaks under 0 dBFS with headroom.

### File formats and import
| Engine | Short, frequent SFX | Music, voice, long ambience | Notes |
|---|---|---|---|
| Godot 4 | WAV | Ogg Vorbis (MP3 on mobile/web if CPU is tight) | Docs: WAV is cheap on CPU and allows hundreds of voices; Ogg is smallest but heaviest on CPU [src]. 16-bit 44 kHz mono WAV is 88 KB per second; Ogg 128 kb/s stereo is 16 KB per second [src]. |
| Unity 6 | PCM (or ADPCM for noisy frequent ones) | Vorbis, Streaming for long | Decompress On Load for small clips; Compressed In Memory when memory is tight; Streaming for long music/ambience (about 200 KB overhead each) [src]. ADPCM is about 3.5 times smaller than PCM and cheap on CPU; good for footsteps, impacts, weapons [src]. |
| Roblox | upload WAV/OGG/MP3/FLAC; Roblox transcodes | same | see below |
- Godot import: Force Mono cuts stereo size by 50%; Trim removes silence below -50 dB; Normalize sets peak to 0 dB (avoid for a set that needs matched levels); 24-bit and rates above 48 kHz give no audible gain; voices can be mono at 22 kHz [src].
- Unity: Force To Mono is peak-normalized after downmix; Preload Audio Data off means Play loads on demand and can delay [src]. Clips on Chromium-based WebGL builds default Compressed In Memory to Decompress On Load [src].
- Make SFX mono unless they truly need width; the engine pans mono sources in 3D. Music and ambience beds can be stereo.
- Loop points: trim to zero crossings; Godot WAV has loop begin/end in samples, Ogg and MP3 only a simple loop plus offset [src].

### Roblox audio upload rules [src, Creator docs, checked 2026-12-03]
- Formats: .mp3, .ogg, .wav, .flac. Under 20 MB, under 7 minutes, sample rate up to 48 kHz. Mono or stereo (also 3.0 and 5.1).
- Free imports per 30 days: 2,000 for ID-verified accounts, 100 for unverified. The page says a daily limit was replaced by a monthly one; date not given.
- You must own the rights. Uploads are private at first, can be reused in any project after moderation, and you grant access to friends or experiences.
- Sound effects cannot show on a game's details page but can go to the Creator Store. Songs need ID verification, moderation, and play and age minimums (values not given).
- Studio transcodes uploads; failures usually mean a bad header, so re-export from a current tool.
- Import via Asset Manager, Creator Dashboard or Open Cloud.
- Practical: mass-produced Roblox games share a sound kit; upload once, log each id and license in ASSETS.md ([[gl-audio-lessons]]).

## Gotchas
- Normalizing every file to 0 dB makes quiet sounds (footsteps) as loud as explosions. Set relative levels in the engine or mixer.
- Setting volume on the clip not the bus means the player's slider does not reach it ([[gl-audio-design]]).
- Preload short SFX; loading a big file on first play stalls the first hit.
- Web audio needs a user gesture before it plays.

## Related
- [[gl-audio-design]] — buses, ducking, checklist
- [[gl-audio-by-engine]] — engine code recipes
- [[godot-audio]] — Godot bus and randomizer details
- [[rbx-sound-and-atmosphere]] — Roblox sound placement and kit
- [[math-decibels-and-log-scales]] — dB and LUFS math
- [[sd-fundamentals]] — making variants
- [[free-game-assets]] — licenses for uploaded sounds

## Sources
- https://create.roblox.com/docs/audio/assets — upload formats, limits (checked 2026-12-03)
- https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_audio_samples.html — WAV vs Ogg vs MP3 (checked 2026-12-03)
- https://docs.unity.com/en-us/engine/6000.0/manual/audio/reference/class-audio-clip — load types, compression (checked 2026-12-03)
- https://audiokinetic.com/en/mastering-a-game-with-wwise-part1 — console -24 LUFS (via search summary; page returned 403 to fetch, 2026-12-03)
- https://www.audiogang.org/wp-content/uploads/2015/04/IESD-Mix-Ref-Levels-v03.02.pdf — mobile -16 LUFS (via search summary, 2026-12-03)
- https://designingsound.org/2013/02/different-loudness-ranges-for-console-and-mobile-games/ — older Sony targets (via search summary, 2026-12-03)
