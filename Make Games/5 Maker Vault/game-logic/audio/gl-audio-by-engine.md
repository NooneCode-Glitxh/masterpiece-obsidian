---
description: 'How to build the audio system (buses, volume sliders, 3D sound, variation, ducking, music layers, footsteps) in Roblox Luau with SoundGroup, Godot 4 with AudioServer buses and AudioStreamRandomizer, and Unity 6 with AudioMixer. Read when wiring sound.'
tags: [game-logic, audio, by-engine, roblox, godot, unity, mixer]
updated: 2026-12-03
---
# Audio system: by engine

Rules first: [[gl-audio-design]].

### Roblox
**Shared kit:** `SoundBus` module that creates `SoundGroup`s (Music, Sfx, Voice, Ambience, Ui) under SoundService at startup; `Sfx.play(id, parent)` with variation; a music crossfader; a footstep material table. **Per game:** sound ids, music stems, mix levels. **Quality floor:** every sound routed to a group, sliders work and persist, voice cap, only ids the game is allowed to use.

Verified (SoundGroup page): create `Instance.new("SoundGroup")` parented to `SoundService`, assign `Sound.SoundGroup`, change `SoundGroup.Volume` at runtime, parent effects such as `ReverbSoundEffect` to a group. From memory, unverified: nested SoundGroups, `Sound.PlaybackSpeed` for pitch, `Sound.RollOffMode` / `RollOffMinDistance` / `RollOffMaxDistance`, `SoundService:PlayLocalSound`, `Humanoid.FloorMaterial` for footsteps, `CompressorSoundEffect` with side-chain for ducking.
```lua
--!strict
local SS = game:GetService("SoundService")
local groups: {[string]: SoundGroup} = {}
for _, name in {"Music", "Sfx", "Voice", "Ambience", "Ui"} do
	local g = Instance.new("SoundGroup"); g.Name = name; g.Parent = SS; groups[name] = g
end
local last: {[string]: number} = {}
local function play(def: {ids: {string}, bus: string, pitch: number}, parent: Instance)
	local s = Instance.new("Sound")
	local i = math.random(#def.ids); if def.ids[i] == last[def.bus] and #def.ids > 1 then i = i % #def.ids + 1 end
	last[def.bus] = def.ids[i]
	s.SoundId = def.ids[i]; s.SoundGroup = groups[def.bus]
	s.PlaybackSpeed = 1 + (math.random() * 2 - 1) * def.pitch
	s.Parent = parent; s:Play(); s.Ended:Once(function() s:Destroy() end)
end
```
Gotchas: a destroyed parent kills its sound; play world sounds on an attachment or part, UI sounds on SoundService; the slider applies to `SoundGroup.Volume` (0 to 1 scale), keep the slider value in the profile; too many live Sounds lag, so reuse a pool for hot events. Depth: [[rbx-sound-and-atmosphere]], [[ui-and-feel]], [[performance]], kit [[rbx-reusable-game-kit]].

### Godot 4
Verified: buses live in the Audio panel, Master on the left, children route to a bus further left, effects stack in order, players pick a bus by name (renaming a bus falls back to Master), silent buses auto-disable, layout saved as `res://default_bus_layout.tres`. `AudioStreamRandomizer` wraps a pool with `playback_mode` (random with no repeat by default), `random_pitch` (multiplier range from reciprocal to value), `random_volume_offset_db`, `add_stream(index, stream, weight)`. From memory: `AudioServer.get_bus_index`, `set_bus_volume_db`, `set_bus_mute`, `linear_to_db`, `AudioStreamPlayer3D` (`max_distance`, `unit_size`, attenuation model), `AudioEffectCompressor` with side-chain for ducking, `AudioStreamPlayer.play(from_position)`.
```gdscript
# Autoload Sound.gd
func set_bus_linear(bus: StringName, v: float) -> void:
	var i := AudioServer.get_bus_index(bus)
	AudioServer.set_bus_volume_db(i, linear_to_db(v))
	AudioServer.set_bus_mute(i, v <= 0.001)
func play_at(stream: AudioStream, pos: Vector3) -> void:
	var p := AudioStreamPlayer3D.new(); p.stream = stream; p.bus = &"Sfx"
	add_child(p); p.global_position = pos; p.finished.connect(p.queue_free); p.play()
```
Adaptive music: one `AudioStreamPlayer` per stem on a Music bus, tween each `volume_db`; or an `AudioStreamSynchronized` (from memory, 4.3+). Gotchas: `AudioStreamPlayer3D` needs a listener (Camera3D or `AudioListener3D`); web export requires a gesture before sound. Depth: [[godot-audio]], [[godot4-patterns]], [[godot-project-architecture]].

### Unity 6
Verified (overview and API sketch): `AudioMixer` with groups, snapshots and exposed parameters; mixer volume is in dB, so convert linear sliders with `Mathf.Log10(v) * 20`; `mixer.SetFloat("MusicVol", db)`; `AudioMixerSnapshot.TransitionTo(t)` and `mixer.TransitionToSnapshots(snaps, weights, t)`; ducking is built in the mixer with a Send on the trigger group, a Receive and a Duck Volume on the ducked group (Threshold, Ratio, Attack Time, Release Time). `AudioSource.outputAudioMixerGroup`, `spatialBlend`, `rolloffMode`, `PlayOneShot` from memory.
```csharp
public class Sfx : MonoBehaviour {
    [SerializeField] AudioMixer mixer; [SerializeField] AudioSource src;
    public void SetVolume(string param, float linear) =>
        mixer.SetFloat(param, linear > 0.0001f ? Mathf.Log10(linear) * 20f : -80f);
    public void Play(AudioClip[] clips, float pitchJitter = 0.08f) {
        src.pitch = 1f + Random.Range(-pitchJitter, pitchJitter);
        src.PlayOneShot(clips[Random.Range(0, clips.Length)]);
    }
}
```
Gotchas: exposed parameters must be named and exposed or `SetFloat` returns false; set mixer values in `Start`, not `Awake`, because mixer params can be unready earlier (reported behavior, verify); snapshots override direct SetFloat on the same parameter. Depth: [[unity-architecture-patterns]], [[unity-performance]].

## Related
- [[gl-audio-design]] — mix targets and rules
- [[gl-visual-by-engine]] — shared feedback events
- [[gl-npc-by-engine]] — noise as perception input
- [[gl-save-and-load-by-engine]] — saving slider values
- [[gl-world-by-engine]] — reverb and ambience zones
- [[godot-audio]] — the full Godot audio note
- [[rbx-sound-and-atmosphere]] — the full Roblox sound and atmosphere note

## Sources
- docs.godotengine.org/en/stable/tutorials/audio/audio_buses.html and classes/class_audiostreamrandomizer.html (2026-12-03)
- create.roblox.com/docs/reference/engine/classes/SoundGroup (2026-12-03)
- docs.unity.com/en-us/engine/current/manual/audio/mixer/overview (2026-12-03; the scripting reference was not fetched)
