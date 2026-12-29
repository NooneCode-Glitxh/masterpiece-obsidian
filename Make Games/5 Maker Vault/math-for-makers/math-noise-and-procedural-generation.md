---
description: 'Noise for procedural content: hash functions, value vs Perlin vs simplex, fBm octaves (lacunarity, gain), domain warping, Poisson-disk placement, wave function collapse overview, seeded worlds. Read before generating terrain, textures, clouds, shaders, levels, loot placement or any organic randomness.'
tags: [math-for-makers]
updated: 2026-12-03
---
# Noise and procedural generation

Use when: terrain and caves, clouds, water, fire and shader textures, wobble and idle motion, scattering trees or props, dungeon/room layouts, anything that should look organic but be reproducible from a seed.

## Random vs noise
White noise (plain random per cell) has no relation between neighbors: static. Coherent noise gives smooth, correlated values: nearby inputs give nearby outputs. The Book of Shaders describes Perlin-style noise as sine-like: fairly constant amplitude and a narrow frequency band, but irregular. Summing scaled copies of it is what makes natural-looking results.

## The pieces
1. Hash: integer coordinates plus seed to a pseudo-random number. Deterministic, stateless, no RNG object, works in shaders and in parallel.
2. Interpolate between lattice values with a smooth fade (not linear, which shows grid creases).
3. Layer octaves (fBm).

```js
// JS (tested): hash, smooth value noise, fBm. Output 0..1
function hash2(x, y, seed = 0) {
  let h = (x * 374761393 + y * 668265263 + seed * 2147483647) | 0;
  h = Math.imul(h ^ (h >>> 13), 1274126177); h ^= h >>> 16;
  return (h >>> 0) / 4294967296;
}
const fade = t => t * t * t * (t * (t * 6 - 15) + 10);   // Perlin's smootherstep
const lerp = (a, b, t) => a + (b - a) * t;
function valueNoise(x, y, seed) {
  const xi = Math.floor(x), yi = Math.floor(y), u = fade(x - xi), v = fade(y - yi);
  return lerp(lerp(hash2(xi, yi, seed), hash2(xi + 1, yi, seed), u),
              lerp(hash2(xi, yi + 1, seed), hash2(xi + 1, yi + 1, seed), u), v);
}
function fbm(x, y, oct = 5, lac = 2, gain = 0.5, seed = 0) {
  let sum = 0, amp = 1, norm = 0, f = 1;
  for (let i = 0; i < oct; i++) { sum += amp * valueNoise(x * f, y * f, seed + i * 131); norm += amp; amp *= gain; f *= lac; }
  return sum / norm;
}
```
Ran it over 40,000 samples: range 0.094 to 0.917, mean 0.476. Summing octaves pulls values toward the middle, so thresholds chosen for single noise will not match. Remap by measuring min/max, not by assuming 0..1 is filled.

Engines already ship noise; use theirs first:
- Godot 4: `FastNoiseLite` (Perlin, simplex, cellular, fractal built in; set `fractal_octaves`, `frequency`, `seed`).
- Roblox Luau: `math.noise(x, y, z)` (Perlin-based). Sample its range before mapping; never assume it fills -1..1.
- Shaders: write your own hash plus value or gradient noise; The Book of Shaders chapters 10-13 walk through it.

## Value vs gradient (Perlin) vs simplex
| Type | What it interpolates | Look | Cost | Notes |
|---|---|---|---|---|
| Value noise | random values at lattice points | blocky, grid-aligned blobs | cheapest | fine for clouds and quick masks if faded well |
| Perlin (gradient) | random gradients, dot with offset | smoother, more isotropic | moderate | Perlin's 2002 "improved noise" uses the fade 6t^5-15t^4+10t^3 |
| Simplex | gradients on a simplex grid | fewer axis artifacts, scales better to 3D/4D | cheaper in high dimensions | the original patent covered 3D+ use and was reported expired in 2022 (not verified here) |
| Cellular / Worley | distance to nearest random feature point | cells, cracks, stone, water caustics | moderate | `F2 - F1` gives cell edges |
Pick value noise for speed or mild looks, Perlin or Godot's built-in for terrain, cellular for rocks and cracks.

## fBm octaves
Each octave: frequency times lacunarity (usually 2), amplitude times gain (usually 0.5, the standard "1/f" feel). The Book of Shaders shows the loop with `st *= 2.` and `amplitude *= .5`.
- More octaves add fine detail at higher cost; stop once the octave's wavelength is under a pixel or a few world units.
- Gain 0.5 is natural terrain; higher gain (0.6-0.7) is rougher and more chaotic.
- Variants: turbulence (sum `abs(noise)`, billowy fire and marble), ridged (`1 - abs(noise)` squared, mountain ridges).
- Different seed or offset per octave so octaves do not align (done above with `seed + i*131`).

## Domain warping
Feed noise a distorted input: `fbm(p + k * fbm(p + offset))`. Inigo Quilez's warping technique gives swirling, marble and flow looks; nest once or twice, three is rarely worth it. Cheap way to destroy the "obviously Perlin" look.

## Scattering points: Poisson disk
Uniform random points clump and leave holes. Poisson-disk sampling keeps a minimum distance r between points while filling space evenly: good for trees, rocks, spawn points, stars. Bridson's 2007 algorithm: keep a background grid of cell size `r / sqrt(2)` (at most one point per cell), an active list, and for each active point try k = 30 candidates in the annulus r to 2r; accept those with no neighbor closer than r; drop the active point after k failures. O(n). A cheaper cheat: jittered grid (one random point per grid cell).

## Wave function collapse (overview)
Constraint-based tile placement: each cell holds a set of possible tiles; repeatedly pick the cell with the fewest options (lowest entropy), choose a tile by weight, then propagate adjacency rules to neighbors, removing impossible options. Contradictions require backtracking or restart. Use it for dungeons, towns, texture synthesis from a small sample; it needs good adjacency data, and big maps usually do chunked generation. Original: Maxim Gumin's WaveFunctionCollapse repository. Other options for levels: BSP rooms, random walk/drunkard caves, cellular automata caves (fill 45%, smooth with a 5-neighbor rule for a few passes).

## Seeded, infinite worlds
Derive everything from `hash(worldSeed, chunkX, chunkY, layerId)`. A layer id per feature type prevents trees and ores correlating. Never consume a shared RNG in the order the player explores, or the world depends on the walking path. Same seed must give the same result on every machine: avoid platform `rand()` and be careful with float noise across GPUs/CPUs for gameplay-critical data (see [[math-numerical-gotchas-and-fixed-timestep]]).

## Gotchas
- Integer hash overflow is intentional; in JS use `Math.imul` and `|0`, in Luau use `bit32` or doubles within 2^53, in GDScript 64-bit ints.
- Negative coordinates: use `floor`, not `int()` / truncation, or noise mirrors across zero.
- Large coordinates lose float precision and noise gets blocky; offset or subtract the chunk origin first.
- Perlin returns values clustered near the middle; remap with min/max or `smoothstep` for contrast.
- Visible repetition if the hash is poor (`sin(dot(...))*43758.5453` shader hash has patterns on some GPUs and at large inputs); use an integer hash when you can.
- 3D noise cost: 8 lattice lookups per octave per sample; bake to a texture for runtime shaders.

## Related
- [[math-probability-and-expected-value]] — seeded RNG and weighted picks
- [[math-interpolation-easing-and-smoothing]] — the fade curves used in noise
- [[blender-lowpoly-and-psx-modeling]] — noise-driven displacement and textures in Blender
- [[godot4-patterns]] — FastNoiseLite in Godot projects
- [[gl-world-design]] — chunking and level structure that noise fills
- [[genre-roguelike]] — procgen levels in roguelikes
- [[genre-sandbox-creative]] — Minecraft-style generated terrain

## Sources
- The Book of Shaders, Fractal Brownian Motion: https://thebookofshaders.com/13/ (checked 2026-12-03; code listings were stripped in the fetch, the turbulence loop and noise description were readable)
- Inigo Quilez articles (warping, fbm): https://iquilezles.org/articles/warp/ — not fetched; technique known from the article series.
- Perlin, "Improving Noise" (SIGGRAPH 2002); Bridson, "Fast Poisson Disk Sampling in Arbitrary Dimensions" (SIGGRAPH 2007 sketch); Gumin, github.com/mxgmn/WaveFunctionCollapse — cited from memory, not fetched.
- JS code run in node 2026-12-03 (determinism, range, mean).
