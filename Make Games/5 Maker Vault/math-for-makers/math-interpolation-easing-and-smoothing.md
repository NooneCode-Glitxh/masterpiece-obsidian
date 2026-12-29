---
description: 'Lerp, frame-rate-independent smoothing (1 - exp(-k*dt)), smoothstep and easing formulas, critically damped springs, Bezier curves, remap and shaping functions. Read before writing any camera follow, UI animation, value smoothing, fade or tween.'
tags: [math-for-makers]
updated: 2026-12-03
---
# Interpolation, easing and smoothing

Use when: anything moves, fades, follows or blends: camera follow, health bar catch-up, UI transitions, audio parameter smoothing, color blends. Timing numbers (how long, which curve per situation) live in [[motion-and-timing]]; this note is the math underneath.

## Basics
```
lerp(a, b, t)   = a + (b - a) * t          t in 0..1; t=0 gives a, t=1 gives b
inverse_lerp    = (v - a) / (b - a)        where along a..b is v
remap(v, a,b, c,d) = lerp(c, d, inverse_lerp(v, a, b))
clamp01(t)      = min(max(t, 0), 1)        clamp t unless you want extrapolation
```
`a + (b-a)*t` is exact at t=0 and monotonic; `a*(1-t) + b*t` is exact at t=1. Either is fine for games.

## The big one: frame-rate-independent smoothing
`x = lerp(x, target, 0.1)` every frame is the most common bug in game code. It moves 10% per frame, so 144 fps converges 2.4x faster than 60 fps. Verified: after 1 second, 30 fps reaches 95.8% of the way and 144 fps reaches 99.99997%.

Correct form (exponential decay):
```
x = lerp(x, target, 1 - exp(-k * dt))      k = speed in 1/seconds; bigger = snappier
k = ln(2) / halfLife                       halfLife = seconds to cover half the remaining gap
```
Derivation (Rory Driscoll): if each unit of time keeps fraction r of the gap, after dt it keeps r^dt, so `s = 1 - r^dt`, and with `r = e^-k` that is `1 - exp(-k*dt)`. Verified numerically: result after 1 s at k=10 is 0.99995460 at 30, 144 and 1000 fps (identical to 7 digits). It also never overshoots, even if dt spikes, unlike `k*dt` which exceeds 1 when dt > 1/k.
```gdscript
# GDScript
x = lerp(x, target, 1.0 - exp(-k * delta))
```
```lua
-- Luau (RunService.Heartbeat gives dt)
x = x + (target - x) * (1 - math.exp(-k * dt))
```
```js
x += (target - x) * (1 - Math.exp(-k * dt));
```
```cpp
// C++ (per-sample in a JUCE plugin: dt = 1/sampleRate; or use juce::SmoothedValue)
x += (target - x) * (1.0f - std::exp(-k * dt));
```
Rule of thumb: k = 5 is lazy (63% in 0.2 s), k = 10-15 is snappy UI, k = 25+ is nearly instant. It never reaches the target exactly; snap when `abs(target-x) < eps` so animations and "is idle" checks can end.

## Easing and shaping curves (t in 0..1)
```
smoothstep(t)    = t*t*(3 - 2*t)                 zero slope at both ends; smoothstep(0.5)=0.5, (0.25)=0.15625
smootherstep(t)  = t*t*t*(t*(6*t - 15) + 10)     Perlin's version, zero 1st and 2nd derivative at ends
easeInQuad(t)    = t*t
easeOutQuad(t)   = 1 - (1-t)*(1-t)
easeOutCubic(t)  = 1 - (1-t)^3                   good default for enter / settle
easeInCubic(t)   = t^3                           good default for exit
easeInOutCubic(t)= t<0.5 ? 4*t^3 : 1 - (-2t+2)^3 / 2
easeOutBack(t)   = 1 + c3*(t-1)^3 + c1*(t-1)^2   c1=1.70158, c3=c1+1  (overshoot ~10%)
```
`smoothstep(edge0, edge1, x)` in GLSL/HLSL/Godot shaders = `smoothstep(inverse_lerp clamped)`; use it for soft thresholds, fades and anti-aliased edges.

Inigo Quilez's function page has many more shapers; the ones worth remembering:
```
gain(x,k):     a = 0.5*pow(2*(x<0.5 ? x : 1-x), k);  return x<0.5 ? a : 1-a     // S-curve, k>1 steeper middle
parabola(x,k): pow(4*x*(1-x), k)                       // 0 at ends, 1 at middle: bounce, pulse, vignette
expImpulse(x,k): h=k*x; return h*exp(1-h)              // fast attack, slow decay, peak 1 at x=1/k: hit flash, punch
cubicPulse(x,c,w): x=abs(x-c); x>w ? 0 : 1 - (x/w)^2*(3-2*x/w)   // smooth bump at c, width w
```
Easing applies to progress, not to the thing: `p = ease(t); pos = lerp(a, b, p)`. Fixed-duration tweens want these; open-ended following wants the exponential smoothing above (it is the ease-out with no end time, and it handles retargeting mid-motion gracefully).

## Critically damped spring (smooth follow with velocity)
Use when a target changes at arbitrary moments and you want continuous velocity (camera, cursor ring, draggable panel). Exact solution, stable at any dt, no overshoot:
```
omega = stiffness in 1/seconds; bigger = faster (omega 10 covers 96% of the gap in 0.5 s, verified below)
e = exp(-omega*dt); d = x - target
newX = target + (d + (v + omega*d)*dt) * e
newV = (v - (v + omega*d)*omega*dt) * e
```
Verified: x after 0.5 s from 0 to target 1 with omega=10 is 0.9596 at 30, 60 and 240 fps (match to 14 digits). Use a velocity of 0 start. For a little overshoot ("bouncy"), use an underdamped spring with a damping ratio < 1; do not hand-tune `v += (target-x)*stiffness` with semi-implicit Euler without a fixed timestep (see [[math-numerical-gotchas-and-fixed-timestep]]).

## Bezier basics
```
cubic B(t) = (1-t)^3*P0 + 3*(1-t)^2*t*P1 + 3*(1-t)*t^2*P2 + t^3*P3
tangent at 0 points toward P1; at 1 points from P2
```
CSS `cubic-bezier(x1,y1,x2,y2)` is a Bezier with P0=(0,0), P3=(1,1) where x is time and y is progress. You are given time x and need y, so solve `Bx(t) = x` for t (Newton's method with 4-8 iterations, bisection as fallback), then evaluate By(t). x1 and x2 must stay in 0..1 or x stops being monotonic. y values outside 0..1 give overshoot.
Evaluating a path at equal t steps does not move at constant speed; for even spacing, build a length table and look up by distance.

## Gotchas
- Naive per-frame lerp factor = frame-rate dependent. Always `1 - exp(-k*dt)` or a fixed timestep.
- Lerping angles: `lerp(350, 10, 0.5)` gives 180, not 0. Wrap the delta first: `d = fmod(b - a + 540, 360) - 180; a + d*t`. Godot has `lerp_angle`; Roblox: use CFrame lerp or quaternions.
- Lerping rotations as Euler angles gimbals and skews; use quaternion slerp (see [[math-vectors-and-transforms]]).
- Lerping colors in sRGB looks muddy through the middle; lerp in linear light or OKLab for gradients.
- Un-clamped t extrapolates. For tweens clamp; for "overshoot on purpose" use easeOutBack, not unclamped lerp.
- `smoothstep` with edge0 == edge1 divides by zero in hand-written versions.
- Linear easing on movement reads as robotic; linear is right only for spin, progress fills, marquees.

## Related
- [[motion-and-timing]] — durations and which curve per situation
- [[game-feel]] — camera lag, hit pause, juice; this note is its math
- [[juce-dsp-building-blocks-cookbook]] — SmoothedValue and parameter smoothing in plugins
- [[math-vectors-and-transforms]] — slerp, angle wrapping
- [[math-numerical-gotchas-and-fixed-timestep]] — fixed timestep for springs and physics

## Sources
- Rory Driscoll, Frame rate independent damping using lerp: https://www.rorydriscoll.com/2016/03/07/frame-rate-independent-damping-using-lerp/ (checked 2026-12-03)
- Inigo Quilez, Useful little functions: https://iquilezles.org/articles/functions/ (checked 2026-12-03)
- Spring formula and smoothstep values verified by running them locally 2026-12-03; the spring derivation itself was not re-read from a source page (it is the standard critically damped closed form).
- easeOutBack constants and Newton-solve approach for CSS curves: common reference values (easings.net), not fetched.
