---
description: 'Game feel / juice recipes in Godot 4: hit-stop, screen shake (trauma), tween easing, audio variation, input buffering, coyote time, with numbers and how reliable each is. Read before adding or tuning any feedback.'
tags: [game-dev, godot, feel]
updated: 2026-12-03
---
# Game feel (juice) recipes

## Recommendations
Starting values to tune by playing, not laws. Reliability tag: **[src]** = in a source I read, **[rule]** = rule of thumb, sources disagree or I only saw a search snippet.
- Same-frame response to every input (flash, sound, scale pop). Result may land a beat later. Never a silent action.
- Hit-stop: set `Engine.time_scale` to ~0.05 (not 0) for ~0.08 s **[src: one Godot tutorial]**. Frame-count guidance **[rule]**: light 2-4 frames, medium 4-8, heavy 8-12 at 60 fps; >~20 frames reads as a bug. For a turn-based/card game use it only on the big payoff (jackpot, shot lands), not every click.
- Shake: trauma model, offset = max_offset * trauma^2 **[rule; attributed to Eiserloh GDC 2016, talk not read]**. Starting numbers from the Godot tutorial **[src]**: `MAX_SHAKE` 14 px (2D), decay 3.0 trauma/s, `add_trauma(0.7)` on a hit. Cap trauma at 1.0.
- Easing: `TRANS_BACK` + `EASE_OUT` for pops, `TRANS_CUBIC` + `EASE_OUT` for slides, `TRANS_QUAD`/`TRANS_SINE` for fades. UI 0.08-0.25 s; hero moments 0.3-0.6 s.
- Audio: random pitch + volume per play, never the same sample twice in a row (see below).
- Input forgiveness (action games only): coyote time and jump buffer ~5-6 frames (~0.08-0.1 s) **[rule]**; Celeste is reported at 5 frames coyote (secondary article, not read). Make them named constants and tune.
- Real-time decay: shake, flashes and hit-stop restore must not depend on scaled `delta` (see Gotchas).

## How-to / examples
**Hit-stop autoload** (register as `HitStop`; pattern from the Godot tutorial, API checked against Engine docs):
```gdscript
extends Node
var _token := 0
func freeze(duration := 0.08, scale := 0.05) -> void:
	_token += 1
	var mine := _token
	Engine.time_scale = scale                                # assign, never *=
	await get_tree().create_timer(duration, true, false, true).timeout  # args: time, process_always, process_in_physics, ignore_time_scale
	if mine == _token:
		Engine.time_scale = 1.0
```
Flash that ignores time scale (`Tween.set_ignore_time_scale` exists from 4.4, checked in class docs):
```gdscript
sprite.modulate = Color(4, 4, 4)
var tw := create_tween().set_ignore_time_scale(true)
tw.tween_property(sprite, "modulate", Color.WHITE, 0.15)
```
**Trauma shake, 2D** (decays on real time so hit-stop does not freeze it):
```gdscript
extends Camera2D
const MAX_SHAKE := 14.0
const DECAY := 3.0
var _trauma := 0.0
var _last_usec := 0
func _ready() -> void: _last_usec = Time.get_ticks_usec()
func add_trauma(a: float) -> void: _trauma = clampf(_trauma + a, 0.0, 1.0)
func _process(_d: float) -> void:
	var now := Time.get_ticks_usec()
	var real_dt := (now - _last_usec) / 1_000_000.0
	_last_usec = now
	_trauma = maxf(_trauma - DECAY * real_dt, 0.0)
	var s := _trauma * _trauma                               # squared: small hits stay small
	offset = Vector2(randf_range(-1, 1), randf_range(-1, 1)) * MAX_SHAKE * s
```
Tutorial uses `_trauma` linearly; the squaring line is the trauma-model addition. For 3D, drive `Camera3D.h_offset` / `v_offset` (floats, default 0.0) instead of `offset`, with a max of a few hundredths of a unit, not pixels (tune by eye; 3D value untested).

**Audio variation without code:** `AudioStreamRandomizer`: `random_pitch` (max multiplier, pitch ranges 1/x..x; `1.1` is about +-10 %), `random_volume_offset_db`, `playback_mode` = `PLAYBACK_RANDOM_NO_REPEATS` (value 0, the default) so the same sample doesn't repeat. Add streams with `add_stream(-1, stream)`. Assign it as the `stream` of an `AudioStreamPlayer`.

**Input buffer + coyote (physics-tick counters, Godot 4):**
```gdscript
const COYOTE := 0.1
const BUFFER := 0.1
var _since_ground := 999.0
var _since_press := 999.0
func _physics_process(dt: float) -> void:
	_since_ground = 0.0 if is_on_floor() else _since_ground + dt
	_since_press = 0.0 if Input.is_action_just_pressed(&"jump") else _since_press + dt
	if _since_press <= BUFFER and _since_ground <= COYOTE:
		velocity.y = -JUMP_SPEED
		_since_press = 999.0; _since_ground = 999.0          # consume both
```
Same buffer idea for any game: store the press time, fire when the action becomes legal (e.g. queue a card play during an animation).

## Gotchas
- `Engine.time_scale` scales `delta`, `Timer`, `SceneTreeTimer` and Tweens, not audio (audio speed is `AudioServer.playback_speed_scale`). Docs say keep it above 0.0.
- Hit-stop restore timer needs `ignore_time_scale = true` (4th arg of `create_timer`); without it a 0.08 s wait at scale 0.05 lasts 1.6 s. The `await` must live in an autoload, else `queue_free()` on the hit enemy aborts the function and the game stays slow.
- Overlapping hits: use the token (above) so an older timer doesn't restore time early. Only one system may own `time_scale`.
- `Input.is_action_just_pressed` in `_process` can miss or double-fire relative to physics ticks; read it in the same callback that consumes it (`_physics_process` for movement).
- Tween on a property already being tweened: the newest tween wins; `kill()` the old one when re-triggering a pop.
- Counting/pop numbers: pool the Labels; creating a node per hit in a tight loop is a frame spike.
- Don't stack effects on every event. Shake + hit-stop + flash + zoom on a minor hit trains the player to ignore all of them.
- Celeste forgiveness list (named techniques; the article gives no frame numbers): coyote, jump buffer, halved gravity at jump apex while held, jump/dash corner correction, semi-solid pop-up, wall-jump window of 2 px (super: ~5 px) at 320x180.

## Related
- [[motion-and-timing]] — easing and duration rules shared with UI motion
- [[ui-and-feel]] — Roblox tween snippets for the same juice
- [[responsiveness-and-latency]] — input-to-feedback budgets applied to game input
- [[godot4-patterns]] — Godot code rules for the tween and input snippets
- [[math-interpolation-easing-and-smoothing]] — the formulas behind tweens, springs and smoothing
- [[gl-visual-design]] — engine-independent camera feel, VFX and hit feedback
- [[gl-input-design]] — buffering, coyote time and input that feels instant

## Sources
- https://uhiyama-lab.com/en/notes/godot/hit-feedback-hitstop/ (hit-stop, shake code, 0.08 s / 0.05 scale)
- https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html (Celeste forgiveness techniques, wall-jump pixels)
- https://docs.godotengine.org/en/stable/classes/class_engine.html (`time_scale`, `physics_ticks_per_second` = 60)
- https://docs.godotengine.org/en/stable/classes/class_tween.html
- https://docs.godotengine.org/en/stable/classes/class_audiostreamrandomizer.html
- https://docs.godotengine.org/en/stable/classes/class_camera3d.html (`h_offset`, `v_offset`)
- https://docs.godotengine.org/en/stable/classes/class_input.html
- Seen only as search-result snippets (pages not read; numbers marked [rule]): Eiserloh GDC 2016 "Juicing Your Cameras With Math" (gdcvault.com/play/1023146), GameJuice and FreeGameSprites hit-stop ranges, GameRant Celeste 5-frame coyote claim, ssbwiki.com/Hitlag.
