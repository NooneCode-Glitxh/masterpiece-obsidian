---
description: 'Roblox and Luau tooling on GitHub for a reusable game kit: Rojo, Rokit, Wally, StyLua, luau-lsp, Selene, Lune, jecs, roblox-ts, with license, stars and which ones are archived. Read when setting up or upgrading the Roblox project toolchain.'
tags: [toolbox, roblox, luau]
updated: 2026-12-03
---
# Toolbox: Roblox

Stars and last push from the GitHub API on 2026-12-03. Nothing here was run.

## How-to / examples

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [rojo-rbx/rojo](https://github.com/rojo-rbx/rojo) | Sync files on disk to Studio, so a kit lives in git | MPL-2.0 | 1931 / 2026-10-31 | Every kit-based game; the base of the toolchain |
| [rojo-rbx/rokit](https://github.com/rojo-rbx/rokit) | Toolchain manager: pins Rojo, StyLua, Wally versions per project | MIT | 535 / 2026-09-27 | New machine or CI needs the same tool versions |
| [UpliftGames/wally](https://github.com/UpliftGames/wally) | Package manager for Luau | MPL-2.0 | 526 / 2026-10-12 | Sharing one library across many games |
| [JohnnyMorganz/StyLua](https://github.com/JohnnyMorganz/StyLua) | Luau formatter | MPL-2.0 | 2362 / 2026-12-01 | One style across mass-produced games |
| [JohnnyMorganz/luau-lsp](https://github.com/JohnnyMorganz/luau-lsp) | Language server: type checking and autocomplete outside Studio | MIT | 581 / 2026-12-02 | Editing in VS Code with real types |
| [Kampfkarren/selene](https://github.com/Kampfkarren/selene) | Luau linter | MPL-2.0 | 855 / 2026-11-30 | Catch unused vars and bad patterns in CI |
| [lune-org/lune](https://github.com/lune-org/lune) | Run Luau scripts outside Roblox (build scripts, place file tools) | MPL-2.0 | 1006 / 2026-11-30 | Automating kit generation, tests without Studio |
| [luau-lang/luau](https://github.com/luau-lang/luau) | The language itself: type system docs, analyzer | MIT | 6184 / 2026-12-02 | Reading what the type checker allows |
| [Ukendio/jecs](https://github.com/Ukendio/jecs) | Fast ECS for Luau | MIT | 489 / 2026-12-02 | Thousands of entities (NPCs, projectiles) |
| [roblox-ts/roblox-ts](https://github.com/roblox-ts/roblox-ts) | TypeScript to Luau compiler | MIT | 1349 / 2026-12-01 | Only if you want TypeScript; adds a build step |
| [Sleitnick/RbxUtil](https://github.com/Sleitnick/RbxUtil) | Small utility modules (Signal, Trove, Promise-like, Comm) | MIT | 483 / 2026-11-21 | Cleanup and signals without writing your own |
| [Quenty/NevermoreEngine](https://github.com/Quenty/NevermoreEngine) | Large module collection | MIT | 646 / 2026-12-02 | Mining for ideas; too big to adopt whole |
| [Roblox/jest-roblox](https://github.com/Roblox/jest-roblox) | Official Jest-style test runner | MIT | 52 / 2026-11-10 | Unit tests for kit modules |
| [rojo-rbx/rbx-dom](https://github.com/rojo-rbx/rbx-dom) | Read and write place and model files in Rust | MIT | 205 / 2026-11-18 | Building your own place tooling |

- Archived or stale (skip): `Roblox/roact` (archived), `Sleitnick/Knit` (archived, last push 2024-07-31), `rojo-rbx/remodel` (archived), `red-blox/Red` (archived), `matter-ecs/matter` (last push 2024-12-31, jecs is the active one), `dphfox/Fusion` (last push 2026-02-02, slow), `rojo-rbx/tarmac` (2024-03-05).
- `Roblox/rokit` was not found at that path; the active repo is `rojo-rbx/rokit`.

## Gotchas
- MPL-2.0 tools (Rojo, Wally, StyLua) are fine to use; the license only matters if you change and distribute their own source.
- Wally packages run in your game; read them. Same for any module copied from a toolbox or repo.
- Frameworks go stale fast on Roblox; prefer small modules over a framework you would have to carry.
- Studio-side work still needs the Studio MCP; these tools cover files, types and CI.

## Related
- [[luau-patterns]] — code style that these linters enforce
- [[roblox-resources]] — non-GitHub links
- [[performance]] — why ECS and signal cleanup matter
- [[networking-and-security]] — server-authority rules
- [[data-and-saving]] — saving data in the kit
- [[roblox-lessons]] — what went wrong before

## Sources
- https://github.com/rojo-rbx/rojo
- https://github.com/luau-lang/luau
- GitHub API per repo, read 2026-12-03
