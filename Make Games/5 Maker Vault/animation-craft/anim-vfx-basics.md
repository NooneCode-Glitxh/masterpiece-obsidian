---
description: 'Game VFX craft for 2D and 3D: shape language, timing of an impact effect, flipbooks and texture sheets, particle system settings that matter, Godot GPUParticles and Unity VFX Graph pointers, and where VFX artists share work. Read before building a hit spark, explosion, magic effect or ambient particle.'
tags: [animation-craft, vfx, particles, flipbook, godot, unity]
updated: 2026-12-03
---
# VFX basics for games

Godot shader and particle specifics: [[godot-shaders-and-vfx]]. Hit feedback design and camera: [[gl-visual-design]]. Shake and hit-stop code: [[game-feel]].

## Recommendations
- Effects serve readability first (what hit what, where is the danger), spectacle second. Frame time comes before polish: cap particle counts and test on the target machine.
- Make a handful of strong effects and reuse them with color and scale changes.

## How-to / examples
**Shape language** [community / practice, not from one source]
- Round = soft, friendly, magic, healing. Sharp or spiky = danger, damage, speed. Rings = shockwave or area. Streaks = speed and direction.
- Every effect has a silhouette and a color. One color family per element (fire, ice, poison) so the player learns them.
- Value contrast: the effect must read against the darkest and the brightest background in the level.

**Timing of an impact effect** (a recipe to tune, not a law; [est])
1. Frame 0: hit flash or white sprite, spark burst, sound. Same frame as the hit.
2. 1-6 frames: brightest and biggest moment (the pop). Pair with hit-stop.
3. 6-20 frames: debris, smoke or embers spread out and slow down (ease-out).
4. 20-40 frames: fade the leftovers (alpha and scale down). Total small effect: about 0.3-0.7 s.
Fast in, slow out. Big attack in, long tail. The "anticipation" of an effect is a charge-up glow before a big hit.

**Flipbooks (texture sheets)**
- A flipbook packs frames of an effect in a grid on one texture; a shader or particle system steps through it. Most flipbooks use a power-of-two frame count; leave clear borders so frames do not bleed; more frames in one sheet means less resolution per frame [secondary: VFX docs site, VFX Apprentice].
- Unity VFX Graph has a Flipbook Player block that updates a `texIndex` attribute each frame [src: Unity VFX Graph docs]. Unity released free CC0 flipbook sequences [secondary: Unity blog; check the license page before use].
- For 2D pixel games, hand-drawn frame animation (see [[anim-character-and-sprite]]) is often cheaper and cleaner than particles.

**Particle settings that matter** (Godot GPUParticles3D, from docs [src])
- `amount`: max alive at once, costs performance. `lifetime`: seconds each lives; emission rate = amount / lifetime.
- `one_shot`: emit once then stop (impacts). `explosiveness`: 0 = steady stream, 1 = all at once (bursts).
- `preprocess`: fast-forward so ambient effects start already running. `fixed_fps`: limits update rate (saves cost, can look steppy). `local_coords`: follow the node or use world space (trails want world).
- Visibility AABB: the system only renders while that box is on screen; too small = particles pop out, too big = wasted draw.
- The docs section also covers process material (spawn, accelerations, collision, sub-emitters), trails, turbulence, attractors and emission shapes [src]. Traps for Godot particles: [[godot-shaders-and-vfx]].
- Unity: the built-in Particle System (CPU, simple) or Visual Effect Graph (node graph, GPU, many particles; needs an SRP pipeline like URP/HDRP and compute support; requirements not re-checked) [src: VFX Graph manual intro; requirements secondary].
- Roblox: ParticleEmitter and Beams; keep rates low on mobile (see Roblox notes in [[gl-visual-by-engine]]).

**Cheap tricks that read well**
- Scale pop (0 to 1.2 to 1.0) on spawn, 3-5 frames.
- Additive blend for light and fire; alpha blend for smoke.
- Random rotation and scale per particle so the same flipbook does not look copied.
- Screen-space distortion and bloom sparingly; they cost fill rate.

**Where to learn and borrow**
- realtimevfx.com is the long-running community for game VFX artists. The search run here did not return its pages, so its contents are not checked.
- GDC Vault and the GDC YouTube channel have free VFX talks (e.g. Unity and Riot VFX sessions); specific titles not checked.
- Brackeys VFX bundle on itch.io (listed in search results; license not checked).

## Gotchas
- Overdraw: many large transparent quads hurt more than many small ones. Count screen coverage, not just particle count.
- Effects that hide the enemy telegraph break fairness. Test with the busiest fight.
- Particle seeds: the same random sequence every play looks fake; randomize.
- Hit-stop plus particles: particles on a frozen time scale freeze too; decide if they should (usually keep flashes and shake on real time, see [[game-feel]]).
- Flashing effects have safety limits: [[motion-attention-and-visual-limits]].

## Related
- [[godot-shaders-and-vfx]] — Godot shader and particle traps
- [[gl-visual-design]] — hit feedback, readability rules
- [[game-feel]] — hit-stop, shake, flash code
- [[anim-12-principles]] — timing, exaggeration, secondary action
- [[anim-timing-and-easing]] — easing for scale and fade
- [[anim-character-and-sprite]] — smears and sprite impacts
- [[toolbox-game-feel-and-juice]] — particle and tween libraries
- [[unity-urp-look-and-psx]] — URP setup that VFX Graph sits on

## Sources
- https://docs.godotengine.org/en/stable/tutorials/3d/particles/index.html — section contents, checked 2026-12-03
- https://docs.godotengine.org/en/stable/tutorials/3d/particles/properties.html — GPUParticles3D properties, checked 2026-12-03
- https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.0/manual/index.html — VFX Graph overview, checked 2026-12-03
- https://vfxdoc.readthedocs.io/en/latest/textures/flipbooks/ — flipbook basics (search snippet), checked 2026-12-03
- https://www.vfxapprentice.com/blog/what-are-flipbooks-in-games — flipbook layout advice (snippet), checked 2026-12-03
