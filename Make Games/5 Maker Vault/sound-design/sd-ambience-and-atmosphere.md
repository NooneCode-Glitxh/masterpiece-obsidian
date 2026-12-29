---
description: 'Ambience for games: room tone and beds, layering a bed with random one-shots, dynamic ambience that follows the player or game state, horror atmosphere, and keeping music and SFX from fighting for the same space. Read when a level feels dead, a horror scene is not scary, or the mix is muddy.'
tags: [sound-design, ambience, atmosphere, horror, mixing]
updated: 2026-12-03
---
# Ambience and atmosphere

Ambience is the sound of a place when nothing is happening. It makes silence feel like a location. Roblox placement and mood presets: [[rbx-sound-and-atmosphere]]. Engine bus wiring: [[gl-audio-by-engine]].

## Recommendations
- Horror and dark low-res games rely on mood. Atmosphere should work with the visual preset, not fight it ([[moody-game-art]]).
- Ambience gets its own bus so the player can lower it and so ducking can act on it ([[gl-audio-design]]).

## How-to / examples

### The standard build [secondary]
1. **Bed** (2D or wide): a looping room tone or wind, low and steady. It carries the location's identity, often called "presence".
2. **One-shots**: random sounds placed around the listener at irregular times (creaks, drips, distant thuds, whispers). Vary pitch, volume and low-pass per play.
3. **Emitters**: a few positional sources for things that exist in the space (a fridge hum, a flickering light, a machine). Roblox horror projects use volumetric emitters for room tones ([[rbx-sound-and-atmosphere]]).
- Tuning levers for emotion: the bed level, the one-shot pool, the interval between one-shots, and where they can spawn [secondary, 2026 Akolyta write-up].
- Break a long room tone into chunks played from a random playlist so the loop is not audible [secondary, Designing Sound].
- Room tone is not static: wind, foliage, far traffic or a building hum depending on setting.

### Zones
- One bed per zone; crossfade over 1 to 3 seconds when the player enters or leaves [secondary, Eon Altar write-up]. Indoors: low-pass the outdoor bed rather than cut it, so a door closing feels real.
- Reverb zones: indoor reverb brightness and length by room size (cellar long and dark, closet short and dull).

### Dynamic ambience
- Drive one or two values from the game: intensity (calm to danger), time of day, weather, player health. Fade layers in and out against that value, as with adaptive music ([[gl-audio-design]]).
- Increase one-shot density with tension; remove them just before a scare.
- Low-frequency drone rising slowly makes unease. Specific Hz or levels: not found in sources; test by ear on small speakers.

### Horror atmosphere
- Do not fill every second. Silence and a sound that may or may not be real work better than a constant drone [secondary, Dead Space one-shots cited by Splice].
- Quiet sounds that draw attention (a single step, a door tick) just before the real scare make the hit land [secondary].
- Use sub-bass and low rumble felt more than heard, but remember phone and laptop speakers drop it; give the low drone harmonics ([[snd-saturation-and-harmonics]]).
- Keep the scare stinger separate from the ambience bus ([[sd-game-sfx-recipes]]).

### Music versus SFX space
- Give each its band: music pads and bass live below 500 Hz and in broad mids; hits and footsteps need the 1 to 4 kHz range clear. Cut the music a few dB around 2 to 4 kHz with a gentle EQ if gameplay cues disappear [est].
- Loudness order by default: voice and critical cues, then SFX, then music, then ambience ([[gl-audio-design]]).
- Sidechain or duck music a few dB on big events; do not mute it fully or the scene feels hollow.
- Avoid constant wall-to-wall music in horror; let ambience carry long stretches ([[snd-how-sound-and-hearing-work]]).

## Gotchas
- A loop with an audible seam or a single obvious sound (one bird) becomes irritating in minutes.
- Ambience too loud hides footsteps, and footsteps carry gameplay (NPCs hear them).
- Stereo beds sounding wide in headphones can collapse in mono; check ([[psychoacoustics-for-mixing]]).
- Beds that restart on scene change; keep them persistent.

## Related
- [[rbx-sound-and-atmosphere]] — Roblox emitters, lighting and mood kit
- [[gl-audio-design]] — buses, ducking, adaptive music
- [[sd-game-sfx-recipes]] — stingers and one-shot sounds
- [[sd-game-implementation]] — formats for long loops (Ogg, streaming)
- [[snd-time-and-space-effects]] — reverb and delay for spaces
- [[psychoacoustics-for-mixing]] — masking and mono

## Sources
- https://blog.audiokinetic.com/en/designing-ambience-systems-in-wwise/ — 2D beds, random containers (search summary, checked 2026-12-03)
- https://designingsound.org/2012/11/15/room-tone-emotional-tone-the-importance-of-hearing-ambience — room tone, randomized playlists (search summary, 2026-12-03)
- https://www.gamedeveloper.com/audio/video-game-audio-under-the-hood-eon-altar-ambience-system — beds and sweeteners per zone (search summary, 2026-12-03)
- https://www.akolytagame.com/2026/06/behind-the-scenes-building-the-soundscape-of-akolyta/ — loop, one-shot pool, delay levers (search summary, 2026-12-03)
- https://create.roblox.com/docs/en-us/resources/the-mystery-of-duvall-drive/design-dark-soundscapes — Roblox horror emitters (search result, not read, 2026-12-03)
