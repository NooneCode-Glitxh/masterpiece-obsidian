---
description: 'Libraries and repos for game feel across Godot, Unity, Roblox and web: camera add-ons, tweening (PrimeTween, LeanTween, Flipper, spr, GSAP, anime.js, motion), screen shake, particles (tsParticles), 2D web engines, Godot shader and template repos, with license, stars, last push and stale marks. Read when adding juice to a prototype.'
tags: [toolbox, game-feel, tweening, godot, unity, roblox, web]
updated: 2026-12-03
---
# Toolbox: game feel and juice

Read from the GitHub API on 2026-12-03 [src]. Nothing installed or run. The craft itself (timing, hit stop, shake values) is in [[game-feel]]; this note is where to get code. The search for dedicated open-source juice libraries found little: most feel work is built from tween plus camera plus particles.

## Recommendations
- Use the engine's built-in tween first (Godot `Tween`, Roblox `TweenService`). Add a library only when it removes real work.
- Press feedback must feel instant: start the visual response on the same frame as input.

## How-to / examples
### Godot
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [ramokz/phantom-camera](https://github.com/ramokz/phantom-camera) | Camera add-on inspired by Cinemachine | MIT | 3693 / 2026-12-02 | Follow, framing, transitions |
| [gdquest-demos/godot-shaders](https://github.com/gdquest-demos/godot-shaders) | Free shader library | NOASSERTION | 4258 / 2026-11-19 | Check per-shader license |
| [Maaack/Godot-Game-Template](https://github.com/Maaack/Godot-Game-Template) | Menus, options, pause, scene loader | MIT | 1770 / 2026-11-24 | |
| [Maaack/Godot-Menus-Template](https://github.com/Maaack/Godot-Menus-Template) | Menus only | MIT | 493 / 2026-11-22 | |
| [godotengine/godot-demo-projects](https://github.com/godotengine/godot-demo-projects) | Official demos | MIT | 9871 / 2026-11-25 | Read for tween and particle usage |
| [godot-extended-libraries/godot-next](https://github.com/godot-extended-libraries/godot-next) | Node extensions | MIT | 1000 / **2024-06-29** | Stale |

Small screen-shake and hit-stop repos exist (0-5 stars, found by search, e.g. `Cobo-Makes-Games/godot-screen-shake`, MIT, push 2026-10-23). At that size, write the 20 lines yourself. More in [[godot-addons-worth-it]] and [[godot-shaders-and-vfx]].

### Unity
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [KyryloKuzyk/PrimeTween](https://github.com/KyryloKuzyk/PrimeTween) | Allocation-free tweens | API reports "other" license | 2038 / 2026-11-18 | Read the license file before shipping |
| [dentedpixel/LeanTween](https://github.com/dentedpixel/LeanTween) | Tween engine | none shown | 638 / **2021-12-02** | Stale; do not start new projects on it |
| [Cysharp/UniTask](https://github.com/Cysharp/UniTask) | Async/await for Unity | MIT | 11330 / 2026-10-06 | Also in [[toolbox-godot-and-unity]] |

Camera shake in Unity: Cinemachine's impulse system is the official route (Unity package docs; not fetched today). Feel by MoreMountains is an Asset Store product, not an open repo. DOTween was not found on GitHub under the searched names.

### Roblox
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [Sleitnick/RbxCameraShaker](https://github.com/Sleitnick/RbxCameraShaker) | Camera shake presets | MIT | 131 / **2023-07-06** | Small and complete; stale but simple |
| [Reselim/Flipper](https://github.com/Reselim/Flipper) | Motion library | MIT | 144 / **2021-11-25** | Stale |
| [fraktality/spr](https://github.com/fraktality/spr) | Spring animations | MIT | 151 / 2024-07-31 | |
| [dphfox/Fusion](https://github.com/dphfox/Fusion) | Reactive UI with springs and tweens | MIT | 832 / 2026-02-02 | |
| [Sleitnick/RbxUtil](https://github.com/Sleitnick/RbxUtil) | Utility modules | MIT | 483 / 2026-11-21 | Also in [[toolbox-roblox]] |

See [[ui-and-feel]] for Roblox feel rules.

### Web
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [greensock/GSAP](https://github.com/greensock/GSAP) | Animation platform | API shows none | 31758 / 2026-11-04 | Custom license; read it |
| [juliangarnier/anime](https://github.com/juliangarnier/anime) | Animation engine | MIT | 75472 / 2026-12-01 | |
| [motiondivision/motion](https://github.com/motiondivision/motion) | Animation for JS and React | MIT | 36051 / 2026-12-03 | |
| [tsparticles/tsparticles](https://github.com/tsparticles/tsparticles) | Particles, confetti | MIT | 9148 / 2026-12-03 | |
| [phaserjs/phaser](https://github.com/phaserjs/phaser) | 2D game framework | MIT | 40933 / 2026-12-03 | |
| [kaplayjs/kaplay](https://github.com/kaplayjs/kaplay) | Small game library | MIT | 1857 / 2026-11-26 | |
| [pixijs/pixijs](https://github.com/pixijs/pixijs) | 2D renderer | MIT | 49006 / 2026-12-01 | |

### Bevy
Tween and particles: [[toolbox-rust-and-bevy]] (bevy_tweening, bevy_hanabi).

## Gotchas
- Searches for "godot juice", "unity screen shake", "roblox camera shaker" returned near-zero-star repos only; anything above is the best that exists, not a rich field.
- Unity's `UnityCsReference` is source to read, not a juice library.
- Particle count is the usual frame-time cost; see [[unity-performance]] and [[roblox-lessons]] before stacking effects.

## Related
- [[game-feel]] — timings and values
- [[godot-shaders-and-vfx]] — shader and VFX craft
- [[ui-and-feel]] — Roblox UI feel
- [[toolbox-godot-and-unity]] — engine add-ons
- [[toolbox-roblox]] — Roblox tooling
- [[toolbox-web]] — web tooling

## Sources
- GitHub API repository endpoints — all rows, checked 2026-12-03
- GitHub repository search (screen shake, juice, camera shaker) — weak results noted, checked 2026-12-03
