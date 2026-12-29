---
description: 'Engine-independent design of game audio: buses, mixing, 3D sound, adaptive music, SFX variation, ducking and footsteps, with data shapes, level targets, pitfalls and a checklist. Read before wiring sound into a game or fixing a muddy, repetitive or too-loud mix.'
tags: [game-logic, audio, design, buses, mixing, adaptive-music, sfx, ducking]
updated: 2026-12-03
---
# Audio system: design

Recipes: [[gl-audio-by-engine]].

## Recommendations
- Judge audio by hearing it. Feedback sound must fire with the visual cue on the same frame; late sound reads as lag ([[time-perception-and-sync-thresholds]]).
- Roblox mass production: a shared sound kit (bus groups, a `Sfx.play(id)` helper, music crossfader, footstep material map) and per-game sound ids. Quality floor: volume sliders that work, no clipping, no sound spam, no unlicensed ids.
- Outside Roblox, the full bar applies, including a real bus layout and ducking. Audio engineering background lives in [[psychoacoustics-for-mixing]] and [[math-decibels-and-log-scales]].

## What the system is responsible for
Playing the right sound at the right place, volume and time, and keeping the overall mix intelligible. Sub-parts:
1. **Buses (groups)**: Master with Music, SFX, Voice, Ambience, UI children. The player's sliders control these; designers' ducking rules operate on them.
2. **Mixing**: relative levels set once, then protected. Loudness hierarchy: voice and critical cues over SFX over music over ambience, by default.
3. **3D sound**: position, distance attenuation, panning, occlusion and reverb zones. Many games need only 2D plus a few 3D emitters.
4. **Adaptive music**: layers (stems) fade in and out with intensity, or horizontal re-sequencing on beat boundaries. Driven by a single intensity value (see the director in [[gl-npc-design]]).
5. **SFX variation**: several recordings per event plus random pitch and volume, avoiding the machine-gun effect; a no-immediate-repeat rule.
6. **Ducking**: lower music or ambience while voice or an important cue plays, with attack and release so it is not abrupt.
7. **Footsteps**: surface-material lookup, stride-synced triggers, speed-scaled volume, shared with NPC perception.
8. **Voice limiting**: cap simultaneous voices; drop the quietest or oldest.

## Data shapes
```
SoundDef   { id, clips[], bus, volumeDb, pitchRange, minGap, maxVoices, spatial }
MusicState { track, layers[{stem, targetGain}], beatLength, intensity }
Settings   { masterDb, musicDb, sfxDb, voiceDb }       // saved; stored as 0..1 slider, converted to dB
```
- Client only. The server sends events (`Hit`, `Explosion at pos`); clients choose the sound and play it locally.
- Persist slider values with other settings ([[gl-save-and-load-design]]); store the slider value, not the dB.
- Sound defs are data, so a designer adds a variant without code.

## Rules and numbers
- **Slider mapping**: sliders are linear 0..1; convert with `dB = 20 * log10(x)` and mute below a floor (about -80 dB) ([[math-decibels-and-log-scales]]).
- **Headroom**: keep the Master peak under 0 dB; the Godot docs say to keep the master below 0 dB to avoid clipping. [rule] aim for a few dB of headroom before the final limiter.
- **Variation**: [rule] 3 to 5 clips per frequent event, pitch jitter around plus or minus 5 to 10 percent, volume jitter 1 to 3 dB. Godot's `random_pitch` is a multiplier range from its reciprocal to the value, a handy model for any engine.
- **Ducking**: [rule] duck music 6 to 12 dB under voice, attack under 100 ms, release 300 to 800 ms.
- **Footsteps**: trigger on foot-plant events (animation) or distance traveled, not a fixed timer, so cadence follows speed; vary by surface and speed.
- **Distance**: attenuate with a rolloff curve, min distance for full volume and max distance for silence; use a low-pass with distance for realism.
- **Mono-compatibility and stereo width**: see [[psychoacoustics-for-mixing]].
- **UI sounds** are short, dry and quiet relative to gameplay.

## Gotchas
- Too many simultaneous sources: a 50-hit shotgun burst plays 50 voices. Use voice caps and cooldowns per sound.
- Repetition fatigue: identical footstep or UI click played hundreds of times.
- Loops that click at the seam; trim to zero crossings, loop at sample accuracy.
- Music restarting on scene change; make it persistent, owned by the core ([[gl-system-and-core-design]]).
- Autoplay and unlock rules on the web: audio starts only after a user gesture (relevant to any browser game).
- Volume set on the clip, not the bus, so the slider does not reach it.
- Loudness: new sounds mastered hot against the rest; normalize on import.
- Audio thread blocking: loading large files on play; preload ([[juce-audio-thread-realtime-rules]] for the general rule on not blocking audio).

## How it plugs into other systems
- Visual: one feedback event drives both ([[gl-visual-design]]).
- Player and NPC: footsteps and gunfire are noise events NPCs hear ([[gl-player-design]], [[gl-npc-design]]).
- World: reverb and ambience zones, occlusion ([[gl-world-design]]).
- Input and UI: click and focus sounds ([[gl-input-design]]).
- Core and save: bus volumes loaded at startup before the first sound ([[gl-save-and-load-design]]).

## Checklist
- [ ] Bus tree with Music, SFX, Voice, Ambience, UI under Master
- [ ] Sliders on all buses, saved, and applied at startup
- [ ] Frequent sounds have variants, pitch jitter and voice caps
- [ ] Music ducks under voice; master never clips
- [ ] Footsteps by surface and speed
- [ ] Feedback sound lands on the same frame as the visual
- [ ] Web: unlocked after first gesture

## Related
- [[gl-audio-by-engine]] — SoundGroup, AudioServer, AudioMixer
- [[psychoacoustics-for-mixing]] — masking, loudness, width
- [[multisensory-feedback-and-haptics]] — sound plus touch cues
- [[genre-horror]] — silence, dynamics and dread
- [[genre-rhythm]] — latency-critical audio
- [[godot-audio]] — buses, randomizer and 3D players in Godot
- [[rbx-sound-and-atmosphere]] — positional sound and sound groups on Roblox
- [[math-decibels-and-log-scales]] — dB math for volume sliders and buses

## Sources
- docs.godotengine.org audio buses and AudioStreamRandomizer pages (2026-12-03); Unity AudioMixer overview (2026-12-03). Ducking and variation numbers are [rule].
