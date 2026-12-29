---
description: 'Godot 4 audio: bus layout and per-bus settings volume, sound-variation with AudioStreamRandomizer, AudioStreamPlayer3D attenuation and polyphony, ducking with a compressor sidechain, interactive music (AudioStreamInteractive), sync to music and latency, web audio limits. Read before adding sound, music or a volume menu.'
tags: [game-dev, godot, audio]
updated: 2026-12-03
---
# Godot audio

Sound is half the feel ([[game-feel]]). Docs version 4.7. Snippets are sketches, not run.

## Recommendations
A good baseline: OGG music, short WAV/OGG SFX, about -14 LUFS, per-bus volume in Settings; layered hits, +/-5-10 % pitch variance, never the same sample twice in a row, music ducks under stingers; `SFX` autoload with pooled players; Settings load before the first frame. Avoid harsh left/right ear imbalance; see [[mix-translation-and-stereo]] before panning anything hard.

## How-to / examples
**Bus layout (docs `audio_buses`).** Buses live in the bottom Audio panel; leftmost is Master; each bus routes only to a bus on its left (no loops). Suggested: `Master` < `Music`, `SFX`, `UI`, `Ambience` (all send to Master). Keep Master at or below 0 dB (working range about -60..0). Players reference buses **by name**: renaming a bus drops the reference and the player falls back to Master, so decide names once. A bus silent for a few seconds is disabled with its effects (dark blue meter): fine, but an effect tail may be cut. Layout saves to `res://default_bus_layout.tres` by default. Code that adds buses at runtime must run before players that name them.

**Settings sliders (AudioServer).**
```gdscript
func set_bus_linear(bus: StringName, v: float) -> void:
	var i := AudioServer.get_bus_index(bus)        # -1 if missing
	if i < 0: return
	AudioServer.set_bus_volume_db(i, linear_to_db(clampf(v, 0.0, 1.0)))
	AudioServer.set_bus_mute(i, v <= 0.001)
```
Store linear 0-1 in `ConfigFile` (`[audio] music=0.8`), apply in the `Settings` autoload's `_ready()` ([[godot-save-systems]]). `AudioStreamPlayer` also has `volume_linear` and `volume_db`. `AudioServer.output_device` selects the device (invalid name reverts to "Default").

**Variation: never the same sample twice.** `AudioStreamRandomizer` resource: `add_stream(index, stream, weight)`, `playback_mode` (`PLAYBACK_RANDOM_NO_REPEATS` is the default, also `RANDOM`, `SEQUENTIAL`), `random_pitch` (pitch drawn between 1/value and value; 1.0 = none; 1.07 means about -6.5 % to +7 %), `random_volume_offset_db` (3.0 means -3 to +3 dB). Assign it as the player's `stream`: card flip, chip clack, button hover need nothing else.

**Overlapping hits.** One `AudioStreamPlayer` cuts its own sound when replayed, unless `max_polyphony` > 1 (default 1; extra plays cut the oldest). Raise it (4-8) on the card/chip player instead of a manual pool; keep a small `SFX` pool only for different streams at once. Docs themselves argue against a global sound manager for ownership/allocation reasons ([[godot-project-architecture]]); a pooled `SFX` autoload is acceptable while it owns only its players.

**3D positional audio (`AudioStreamPlayer3D`, class page).** Defaults: `attenuation_model = ATTENUATION_INVERSE_DISTANCE`, `unit_size = 10.0` (bigger = audible farther), `max_distance = 0.0` (0 means no cutoff; above 0 it is a hard linear cutoff that also saves CPU), `panning_strength = 1.0` (0 disables stereo panning), `attenuation_filter_cutoff_hz = 5000` (low-pass for distant sound; 20500 disables), `max_polyphony = 1`, `area_mask` for reverb/bus effects via `Area3D` (e.g. route to an "muffled" bus behind a door), `doppler_tracking` off by default. `play()` queues for the next physics frame. For a small casino room, set `max_distance` around the room size, lower `panning_strength` (for example 0.5) if hard panning feels harsh, and use plain `AudioStreamPlayer` for UI/stingers.

**Ducking (AudioEffectCompressor).** On the `Music` bus add a Compressor with `sidechain = &"SFX"` (bus whose level triggers it). Defaults: `threshold 0 dB` (range -60..0), `ratio 4` (1..48), `attack_us 20` (20..2000), `release_ms 250` (20..2000), `gain 0` (-20..20), `mix 1`. Lower threshold (about -20 dB) and ratio 4+ so a win stinger pulls music down; tune by ear. The docs name this "ducking".

**Interactive music (`AudioStreamInteractive`, class page).** One stream holding clips plus a transition table; assign to a normal player. Order matters: set `clip_count`, `set_clip_stream()`/`set_clip_name()`, **then** `add_transition()`.
```gdscript
# add_transition(from_clip, to_clip, from_time, to_time, fade_mode, fade_beats, use_filler=false, filler_clip=-1, hold_previous=false)
# CLIP_ANY (-1) matches any clip. initial_clip default 0.
# from_time: IMMEDIATE | NEXT_BEAT | NEXT_BAR | END ; to_time: SAME_POSITION | START | PREVIOUS_POSITION
# fade_mode: DISABLED | IN | OUT | CROSS | AUTOMATIC (recommended)
```
Switching at runtime goes through `AudioStreamPlaybackInteractive` (`player.get_stream_playback()`); the class page I fetched did not list `switch_to_clip`, so confirm that method name on its class page before coding. Idea for a casino: ambience clip, tension clip when the bet is large, win clip, all transitioning on next bar. Needs clips authored at one tempo with bars aligned (set BPM/bar info on the imported stream). `AudioStreamSynchronized` and `AudioStreamPlaylist` also exist; not researched.

**Sync to music/latency (docs `sync_with_audio`).** `get_playback_position()` advances in chunks; add `AudioServer.get_time_since_last_mix()` and subtract `AudioServer.get_output_latency()` (docs: can be expensive, do not call every frame; cache it once). Ignore values that go backward. This clock avoids drift for songs of any length. Smaller buffers cut latency but risk crackles (`audio/driver/output_latency` is the base setting; leave default unless measured). For rhythm-critical UI sounds (button press), play on the input event, not on the next `_process`.

**Web (docs `exporting_for_web`).** 4.3+ default is Sample playback via Web Audio: low latency but **no bus effects, reverb or Doppler**, and positional audio can be unreliable. Stream playback restores effects but adds latency, especially without threads. Browsers block autoplay: start audio after a click. `playback_type` on players is marked experimental ([[godot-export-and-steam]]).

**Assets.** Import music as OGG with loop on; keep SFX short, trimmed, normalized consistently (about -14 LUFS for music; SFX loudness relative to it by ear). Per-bus meters in the Audio panel while testing.

## Gotchas
- A renamed bus silently sends to Master.
- `finished` is not emitted on `stop()` or when the node leaves the tree.
- `AudioStreamPlayer.get_stream_playback()` fails when nothing is playing: check `has_stream_playback()`.
- `mix_target` (stereo/surround/center) has no effect with two or fewer speakers.
- Hit-stop/slow-mo: `AudioServer.playback_speed_scale` (default 1.0) scales audio rate; I did not verify whether `Engine.time_scale` also changes audio, so test it and decide deliberately ([[game-feel]]: one owner of `time_scale`).

## Related
- [[game-feel]] — pitch variance, hit-stop and audio interplay
- [[mix-translation-and-stereo]] — stereo/mono translation, avoid harsh panning
- [[godot-save-systems]] — storing settings
- [[godot-export-and-steam]] — web audio limits in export
- [[pcwin-audio-latency-for-daw]] — Windows audio latency background (DAW-side, not Godot)
- [[gl-audio-by-engine]] — the same audio system in Roblox and Unity
- [[gl-audio-design]] — engine-independent audio design
- [[math-decibels-and-log-scales]] — linear_to_db and slider curves

## Sources
- https://docs.godotengine.org/en/stable/tutorials/audio/audio_buses.html, audio_streams.html, sync_with_audio.html (checked 2026-12-03)
- https://docs.godotengine.org/en/stable/classes/class_audiostreamplayer3d.html, class_audiostreamplayer.html, class_audiostreamrandomizer.html, class_audiostreaminteractive.html, class_audioserver.html, class_audioeffectcompressor.html
- https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html
