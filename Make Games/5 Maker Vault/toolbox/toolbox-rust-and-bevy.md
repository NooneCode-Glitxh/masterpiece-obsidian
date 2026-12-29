---
description: 'Bevy 0.20 plugin crates (physics, input, UI, tween, particles, netcode, tilemaps, asset loading, diagnostics) and Rust dev tools (bacon, cargo-deny, linkers, flamegraph) with license, stars, last push and archived marks. Read when adding a crate to a Bevy game or setting up Rust tooling.'
tags: [toolbox, rust, bevy, games]
updated: 2026-12-03
---
# Toolbox: Rust and Bevy

Stars and last push come from the GitHub API on 2026-12-03 [src]. Nothing here was installed or run. Core Bevy, the inspector, awesome-rust and nextest are already in [[toolbox-dev-utilities]]; this note adds the plugin crates and Rust dev tools.

## Recommendations
- Bevy breaks APIs every release. Latest release read from the API: Bevy v0.20.1 (2026-10-28). Pick plugin versions whose Cargo.toml depends on the same Bevy minor.
- Fewest moving parts: add a crate only when it replaces real work. Built-in Bevy covers basic input, audio and UI.

## How-to / examples
Stars / last push. "Bevy dep" is the Bevy version read from the crate's Cargo.toml on main, which may be ahead of the crates.io release.

### Physics, input, UI
| Crate | What | License | Stars / push | Bevy dep |
|---|---|---|---|---|
| [avianphysics/avian](https://github.com/avianphysics/avian) | ECS-native 2D and 3D physics (v0.8.0) | Apache-2.0 | 3320 / 2026-11-30 | not read |
| [dimforge/bevy_rapier](https://github.com/dimforge/bevy_rapier) | Rapier plugin. **Archived**; description says it moved into the rapier repo | none shown | 1581 / 2026-09-24 | n/a |
| [Leafwing-Studios/leafwing-input-manager](https://github.com/Leafwing-Studios/leafwing-input-manager) | Action-style input mapping (v0.22.0 in Cargo.toml) | Apache-2.0 | 976 / 2026-11-26 | 0.20 |
| [simgine/bevy_enhanced_input](https://github.com/simgine/bevy_enhanced_input) | Input contexts and actions (v0.27.2) | Apache-2.0 | 345 / 2026-12-01 | not read |
| [vladbat00/bevy_egui](https://github.com/vladbat00/bevy_egui) | egui inside Bevy, for tools and debug panels (v0.43.1) | MIT | 1446 / 2026-11-16 | not read |
| [bytestring-net/bevy_lunex](https://github.com/bytestring-net/bevy_lunex) | Retained layout engine for game UI | Apache-2.0 | 981 / 2026-10-09 | not read |
| [eckz/bevy_flair](https://github.com/eckz/bevy_flair) | CSS-style UI styling | MIT | 173 / 2026-11-16 | not read |
| [aevyrie/bevy_mod_picking](https://github.com/aevyrie/bevy_mod_picking) | Pointer picking. **Archived** (last push 2025-03-04) | Apache-2.0 | 836 | n/a |
| [nicopap/ui-navigation](https://github.com/nicopap/ui-navigation) | Gamepad UI focus. Stale: last push 2024-06-03, no license shown | none | 105 | n/a |

### Visuals, audio, assets
| Crate | What | License | Stars / push | Bevy dep |
|---|---|---|---|---|
| [djeedai/bevy_tweening](https://github.com/djeedai/bevy_tweening) | Tween animations (v0.17.0) | Apache-2.0 | 580 / 2026-11-01 | not read |
| [djeedai/bevy_hanabi](https://github.com/djeedai/bevy_hanabi) | GPU particles (v0.20.0) | Apache-2.0 | 1457 / 2026-11-01 | 0.20 |
| [rparrett/bevy_prototype_lyon](https://github.com/rparrett/bevy_prototype_lyon) | 2D vector shapes | Apache-2.0 | 815 / 2026-11-10 | not read |
| [StarArawn/bevy_ecs_tilemap](https://github.com/StarArawn/bevy_ecs_tilemap) | Tilemap rendering (pairs with LDtk/Tiled, see [[toolbox-design-and-3d]]) | MIT | 1295 / 2026-10-21 | 0.20 |
| [NiklasEi/bevy_asset_loader](https://github.com/NiklasEi/bevy_asset_loader) | Loading states and asset collections | Apache-2.0 | 717 / 2026-11-24 | not read |
| [NiklasEi/bevy_kira_audio](https://github.com/NiklasEi/bevy_kira_audio) | Kira audio (v0.27.1) | Apache-2.0 | 476 / 2026-10-13 | 0.20 |
| [NiklasEi/bevy_common_assets](https://github.com/NiklasEi/bevy_common_assets) | RON/JSON/TOML asset loaders for data files | Apache-2.0 | 296 / 2026-10-09 | not read |

### Netcode
| Crate | What | License | Stars / push | Bevy dep |
|---|---|---|---|---|
| [simgine/bevy_replicon](https://github.com/simgine/bevy_replicon) | Server-authoritative replication (v0.45.9) | Apache-2.0 | 666 / 2026-12-01 | 0.20 |
| [cBournhonesque/lightyear](https://github.com/cBournhonesque/lightyear) | Prediction, interpolation, rollback (v0.31.0) | Apache-2.0 | 1244 / 2026-11-24 | 0.20 |

### Diagnostics and project start
| Tool | What | License | Stars / push |
|---|---|---|---|
| [aevyrie/bevy_framepace](https://github.com/aevyrie/bevy_framepace) | Frame pacing and frame limiter (0.23.0, Bevy 0.20) | Apache-2.0 | 385 / 2026-11-10 |
| [IyesGames/iyes_perf_ui](https://github.com/IyesGames/iyes_perf_ui) | FPS and entity-count overlay. Stale: last push 2025-05-20, license shows NOASSERTION | unclear | 235 |
| [jakobhellermann/bevy_editor_pls](https://github.com/jakobhellermann/bevy_editor_pls) | In-app editor tools. Stale: last push 2025-04-25 | NOASSERTION | 837 |
| [TheBevyFlock/bevy_cli](https://github.com/TheBevyFlock/bevy_cli) | Bevy CLI and linter (web builds, lints) | Apache-2.0 | 435 / 2026-12-03 |
| [TheBevyFlock/bevy_new_2d](https://github.com/TheBevyFlock/bevy_new_2d) | 2D game template | MIT | 502 / 2026-11-13 |

### Rust dev tools
| Tool | What | License | Stars / push | Note |
|---|---|---|---|---|
| [Canop/bacon](https://github.com/Canop/bacon) | Background checker that reruns check/clippy/test on save | AGPL-3.0 | 3486 / 2026-11-04 | AGPL is fine for a dev tool you run, not link |
| [watchexec/cargo-watch](https://github.com/watchexec/cargo-watch) | Rerun cargo on change. **Archived**; use bacon | CC0-1.0 | 2846 / 2025-01-14 | |
| [EmbarkStudios/cargo-deny](https://github.com/EmbarkStudios/cargo-deny) | License, advisory and duplicate-crate lint | Apache-2.0 | 2518 / 2026-12-03 | Catches GPL crates before they ship |
| [bnjbvr/cargo-machete](https://github.com/bnjbvr/cargo-machete) | Finds unused dependencies | MIT | 1416 / 2026-11-30 | Fewer deps, faster builds |
| [taiki-e/cargo-llvm-cov](https://github.com/taiki-e/cargo-llvm-cov) | Coverage | Apache-2.0 | 1507 / 2026-12-01 | |
| [flamegraph-rs/flamegraph](https://github.com/flamegraph-rs/flamegraph) | Flamegraphs for Rust | Apache-2.0 | 6077 / 2026-11-02 | Windows support not checked |
| [rui314/mold](https://github.com/rui314/mold) | Fast linker | MIT | 17791 / 2026-10-22 | Linux/macOS target; Windows use not checked |
| [wild-linker/wild](https://github.com/wild-linker/wild) | Fast linker | Apache-2.0 | 4153 / 2026-12-03 | Description says Linux and WebAssembly |
| [rust-lang/rustc_codegen_cranelift](https://github.com/rust-lang/rustc_codegen_cranelift) | Cranelift backend for faster debug builds | Apache-2.0 | 2183 / 2026-12-03 | Windows support not checked |
| [tokio-rs/console](https://github.com/tokio-rs/console) | Async debugger | MIT | 4625 / 2026-08-08 | Only for tokio code |

## Gotchas
- Crate names moved: `bevy_egui` is now under `vladbat00`; `bevy_prototype_lyon` under `rparrett`; `wild` under `wild-linker`. Old URLs redirect or 404.
- The inspector (`bevy-inspector-egui`, in [[toolbox-dev-utilities]]) depends on bevy_egui 0.43, so the two move together.
- Cargo.toml on main can be ahead of the crates.io release. Run `cargo add <crate>` and let cargo resolve before trusting the table.
- HN had little on Bevy in 2026 (a few small posts, 2-3 points) [community]. Not a signal either way.

## Recommendations
Suggested starting set for a Bevy project: avian, leafwing-input-manager, bevy_egui + inspector, bevy_asset_loader, bevy_kira_audio, bevy_framepace, bevy_cli.

## Related
- [[rust-bevy-lessons]] — what went wrong in earlier Bevy work
- [[toolbox-dev-utilities]] — Bevy core, inspector, nextest, sccache
- [[toolbox-game-feel-and-juice]] — tweening and camera shake across engines
- [[toolbox-testing-and-ci]] — Actions linters

## Sources
- https://api.github.com/repos/ (stars, license, pushed_at, archived; releases/latest) — numbers above, checked 2026-12-03
- Cargo.toml of each crate on its default branch via the contents API — Bevy dep column, checked 2026-12-03
- https://hn.algolia.com/api/v1/search?query=bevy — HN activity, checked 2026-12-03
