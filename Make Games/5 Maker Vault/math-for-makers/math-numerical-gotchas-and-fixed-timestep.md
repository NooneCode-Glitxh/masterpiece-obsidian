---
description: 'Floating-point precision, epsilon comparisons, jitter far from the origin, integer overflow, and the fixed-timestep accumulator loop (Gaffer on Games) with interpolation and determinism notes. Read before physics, simulation, netcode, big worlds, money or score counters, or any == on floats.'
tags: [math-for-makers]
updated: 2026-12-03
---
# Numerical gotchas and fixed timestep

Use when: physics acts different at different fps, objects shake far from the map center, a sum is off by 0.0000001, a score or currency overflows, replays or multiplayer drift apart, a float equality check fails.

## Floating point in five facts
1. float32 has a 24-bit significand: about 7 decimal digits. double (float64) has 53 bits: about 15-16 digits.
2. Precision is relative: the gap between neighbors grows with magnitude. Measured float32 spacing: 0.0078 at 100,000; 0.0625 at 524,288; 1.0 at 10,000,000; 2.0 above 16,777,216 (2^24).
3. Integers are exact up to 2^24 in float32 (16,777,216; adding 1 to it gives itself, verified) and up to 2^53 (9,007,199,254,740,991) in double. JS numbers and Luau numbers are doubles; GDScript `float` is 64-bit in Godot 4; C++ `float` is 32-bit.
4. Most decimals are inexact: `0.1 + 0.2 == 0.3` is false (verified in Python and JS); ten additions of float32 0.1 give 1.0000001.
5. Subtracting nearly equal numbers cancels the good digits (Bruce Dawson's example: 67329.242 - 67329.234 is 0.0078125, not 0.008). Reorder the math so you subtract small things, not big ones.

## Comparing floats
Never `==` on computed floats. A fixed epsilon (like 1e-6) is wrong at both ends: it is too big for tiny values and smaller than the float gap for large ones (Dawson: FLT_EPSILON 1.19e-7 is the gap only between 1 and 2). Use a mix of absolute and relative tolerance:
```js
function approxEq(a, b, absEps = 1e-9, relEps = 1e-6) {
  return Math.abs(a - b) <= Math.max(absEps, relEps * Math.max(Math.abs(a), Math.abs(b)));
}
```
Tested: `approxEq(0.1+0.2, 0.3)` true; `approxEq(1e9, 1e9+100)` true; `approxEq(0, 1e-12)` true. The absolute term is the safety net near zero, where a relative test always fails. Choose tolerances from the units: 1e-4 m is plenty for gameplay, not for DSP null tests. Godot: `is_equal_approx(a, b)` and `is_zero_approx(x)`. Luau: write the helper above. C++: `std::abs(a-b) <= std::max(absEps, relEps*std::max(std::abs(a), std::abs(b)))`. Often the better fix is not an epsilon at all: compare integers (ticks, cents, whole-pennies), or use `<=` / `>=` ranges, or keep "arrived" as a state flag.

## Far from the origin (large-world jitter)
Position as float32 loses precision as it grows: at 100 km (100,000 m) the step is 7.8 mm, which shows as jitter in meshes, shadows and physics; at 10,000 km it is a full meter. Fixes, in order of effort:
- Stay inside about 10 km of the origin if you can (the usual guidance; test your own scene).
- Floating origin: when the player moves too far, shift everything back so the player is near (0,0,0); do the shift in double or integers.
- Chunk-local coordinates: store `chunkId` (integer) plus local offset; render camera-relative.
- Godot has a double-precision build option for large worlds (`precision=double` at compile time). Roblox and most engines compute transforms in float32.
- Shaders: subtract the camera position on the CPU in double, send small numbers to the GPU. Applies to Minecraft shader work too: world-position math is fine near spawn and noisy very far out.
- Time has the same problem: a float32 seconds counter loses ms precision after about 4.6 hours (2^24 ms = 4.66 h). Use double or integer ticks, and wrap periodic values (`fract(time)`) in shaders.

## Integer overflow
- int32 max 2,147,483,647; one more wraps to -2,147,483,648 (tested in JS with `|0`). In C++ signed overflow is undefined behavior, not a wrap; use `int64_t` or check before adding.
- Currency and score counters: use int64 or doubles below 2^53; store money as integer smallest units (cents/chips), never float, so sums are exact. Show with formatting only.
- Idle/incremental games blow past 2^53 quickly; switch to a big-number format (mantissa + exponent) early, and do not compare big floats for equality.
- Hash functions rely on wrapping on purpose; in JS use `Math.imul` and `>>> 0`.
- Array index math: `(i + n - 1) % n` instead of `(i - 1) % n` (negative modulo differs by language: GDScript/C++ keep the sign, Python and `posmod`/`wrapi` make it positive).

## Fixed timestep (the Gaffer loop)
Variable `dt` physics is unstable and not reproducible: a long frame gives a huge step, integration blows up, collisions tunnel, and the outcome differs per machine. Gaffer on Games, "Fix Your Timestep": keep the simulation at a fixed `dt`, feed it real time through an accumulator, then interpolate when drawing. The article caps frame time at 0.25 s to avoid the "spiral of death" (falling behind makes each frame run more steps, which makes it fall further behind); alternatively clamp max steps per frame and let the sim run slow under load.
```
t = 0; dt = 0.01 (or 1/60); accumulator = 0; previous = current = initialState
loop:
  frameTime = min(now - lastNow, 0.25)
  accumulator += frameTime
  while accumulator >= dt:
      previous = current
      current = integrate(current, t, dt)
      t += dt; accumulator -= dt
  alpha = accumulator / dt
  render( lerp(previous, current, alpha) )     // current*alpha + previous*(1-alpha)
```
Checked numerically: 1000 frames at 144 fps feeding a 60 Hz sim ran 416 steps, matching the expected 416.7. Render interpolation costs one tick of visual latency but makes motion smooth at any display rate.
```gdscript
# Godot: _physics_process already runs a fixed step (physics_ticks_per_second, default 60).
# Put simulation there; smooth the visual in _process via interpolation (Godot 4 has physics interpolation).
```
```lua
-- Roblox: Heartbeat gives variable dt; accumulate and step a fixed sim yourself
local acc, DT = 0, 1/60
RunService.Heartbeat:Connect(function(dt)
  acc += math.min(dt, 0.25)
  while acc >= DT do step(DT) acc -= DT end
  render(acc / DT)
end)
```
```cpp
// JUCE/audio: the audio callback is already fixed-size blocks at sampleRate; compute coefficients from sampleRate, not frame time.
```
Pick `dt` for the stiffest thing in the sim: gameplay 1/60 to 1/120; fast or tiny objects need smaller steps or swept collision.

Determinism (lockstep multiplayer, replays, rollback): same inputs plus same fixed `dt` plus same code must give the same state. Floats are deterministic only on identical binaries and instruction paths; different compilers, CPUs (FMA), or math libraries (sin/cos/pow) can differ in the last bit and diverge over time. Gaffer's "Floating Point Determinism" and "Deterministic Lockstep" cover this. Options: integer or fixed-point math, one shared binary, or avoid lockstep and use server authority with snapshots (what a small Roblox/web game usually wants, see [[small-multiplayer-netcode]]). Also: iterate entities in a stable order, use a seeded RNG owned by the sim, never read wall-clock time inside sim code.

## Gotchas
- Multiplying by `dt` in a variable-step loop makes Euler integration frame-rate dependent when forces are involved (jump height changes with fps). Fixed step fixes this.
- `x += v*dt` then `v += a*dt` (semi-implicit Euler: update velocity first, then position) is more stable than the reverse. Springs: use the closed-form version in [[math-interpolation-easing-and-smoothing]].
- Timers by `+= dt` drift; for long-running schedules use absolute timestamps and compare to a clock.
- Sorting/equality with NaN: NaN != NaN and breaks comparators. Check `isfinite` after division and normalization.
- Float to int: truncation toward zero for negatives; use `floor` for grid cells.
- Debug print rounding hides the bug; print with full precision (`%.9g` for float32, `%.17g` for double).

## Related
- [[small-multiplayer-netcode]] — server authority and snapshots when lockstep is too strict
- [[math-interpolation-easing-and-smoothing]] — render interpolation, springs
- [[math-vectors-and-transforms]] — precision effects on normals and rotations
- [[godot4-patterns]] — physics process vs process in Godot
- [[genre-idle-incremental]] — huge numbers in idle games

## Sources
- Glenn Fiedler, Fix Your Timestep: https://gafferongames.com/post/fix_your_timestep/ (checked 2026-12-03; loop and 0.25 cap taken from it)
- Bruce Dawson, Comparing Floating Point Numbers, 2012 Edition: https://randomascii.wordpress.com/2012/02/25/comparing-floating-point-numbers-2012-edition/ (checked 2026-12-03; first 100k of 230k characters read)
- Game Developer reprint of Dawson, "Float precision from zero to 100 digits" (24-bit mantissa, ~7 digits), seen in search results 2026-12-03.
- Spacing values, 2^24 behavior, 0.1 sums and int wrap measured locally with numpy/node 2026-12-03.
- Gaffer, Floating Point Determinism and Deterministic Lockstep (gafferongames.com): named from memory, not re-read. Godot double-precision build, Roblox float32 transforms, and the "10 km" rule of thumb are general knowledge, not verified here.
