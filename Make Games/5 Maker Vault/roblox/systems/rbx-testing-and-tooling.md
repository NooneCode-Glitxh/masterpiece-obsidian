---
description: 'Rojo project layout and file suffixes, Wally dependencies, Rokit toolchain, StyLua/selene/luau-lsp, Jest Lua tests, Studio multi-client testing and the Network Simulator, and CI via the Luau Execution API; read when setting up or changing a project toolchain.'
tags: [roblox, systems]
updated: 2026-12-03
---
# Testing and tooling

## Recommendations
- Code lives on disk and in git (Rojo), not only in the place file. One template repo carries the toolchain; every new game starts from a copy ([[rbx-reusable-game-kit]]).
- Pin every tool in `rokit.toml` so a fresh machine installs the same versions with one command.
- Format with StyLua, lint with selene, type-check with luau-lsp; run all three in CI. A failing check blocks the merge.
- Unit-test the pure logic (XP curve, weighted roll, trade swap, state reducers). Playtest what needs the engine (feel, physics, UI) with Studio's multi-client mode.
- Put heavy logic in modules with no `game:GetService` at the top so it can be tested without the engine where possible.

## How-to / examples
Rojo project (`default.project.json`), fields confirmed in the project-format docs (`name`, `tree`, `globIgnorePaths`, `emitLegacyScripts`; node keys `$className`, `$path`, `$properties`, `$ignoreUnknownInstances`):
```json
{
  "name": "GameTemplate",
  "globIgnorePaths": ["**/*.spec.luau"],
  "tree": {
    "$className": "DataModel",
    "ReplicatedStorage": { "$className": "ReplicatedStorage",
      "Shared": { "$path": "src/shared" }, "Packages": { "$path": "Packages" } },
    "ServerScriptService": { "$className": "ServerScriptService",
      "Server": { "$path": "src/server" }, "ServerPackages": { "$path": "ServerPackages" } },
    "StarterPlayer": { "$className": "StarterPlayer",
      "StarterPlayerScripts": { "$className": "StarterPlayerScripts", "Client": { "$path": "src/client" } } },
    "Workspace": { "$className": "Workspace", "$properties": { "StreamingEnabled": true } }
  }
}
```
File suffixes (Rojo sync-details page, written for `.lua`; Rojo 7 also accepts `.luau` per community usage, verify in your version): `*.server.lua` Script, `*.client.lua` LocalScript, other `*.lua` ModuleScript; `init.lua`/`init.server.lua`/`init.client.lua` make the folder the script; `*.meta.json` attaches properties; `*.model.json` describes simple instances (a RemoteEvent, a folder). `rojo sourcemap --watch default.project.json --output sourcemap.json` feeds luau-lsp (needs Rojo 7.3+; keep `sourcemap.json` in `.gitignore`).

Toolchain file (`rokit.toml`, format `[tools]` with `name = "owner/repo@version"`; Roblox docs say Wally installs through Rokit like Rojo). Whether selene and StyLua install through Rokit I did not confirm, check `rokit add`:
```toml
[tools]
rojo = "rojo-rbx/rojo@7.6.1"
```
Wally (`wally.toml` sections confirmed: `[package]`, `[dependencies]`, `[server-dependencies]`, `[dev-dependencies]`; names are `scope/name`; realms are `shared` and `server`; commands `wally init`, `wally install`). Output folders `Packages`, `ServerPackages`, `DevPackages` and `wally-package-types` for strict types are widely used but were not confirmed on the pages I read.
```toml
[package]
name = "yourname/game-template"
version = "0.1.0"
realm = "shared"

[dependencies]
Trove = "sleitnick/trove@1.8.0"      # version from the Trove note
[dev-dependencies]
Jest = "jsdotlua/jest@3.10.0"
JestGlobals = "jsdotlua/jest-globals@3.10.0"
```
`wally init` generates the `[package]` block including the registry field; use what it writes.

Formatter and linter:
- StyLua: deterministic; `stylua.toml` options `column_width` (120), `indent_type` (Tabs), `quote_style` (AutoPreferDouble), `call_parentheses` (Always); `syntax = "Luau"` avoids collisions; `stylua --check .` exits 1 on unformatted files (CI).
- selene: Rust linter, config `selene.toml` (`std = "roblox"` and generating the Roblox std is from its docs site, not read by me). Repo shows 2026 footer; maintenance status not confirmed.
- luau-lsp (JohnnyMorganz): language server with Roblox types preloaded; `luau-lsp analyze` is the CLI for CI with full Rojo resolution; flags not confirmed, run `luau-lsp --help`.

Jest Lua (jsdotlua): install `jsdotlua/jest@3.10.0` and `jest-globals@3.10.0` as dev dependencies; tests match `**/*.spec` per `jest.config.lua`, in `__tests__` folders; run from CLI with `run-in-roblox --place <rbxl> --script run-tests.lua` where the script calls `runCLI(...)` and `:awaitStatus()`; requires the `FFlagEnableLoadModule` flag in `ClientAppSettings.json` per its docs. Example:
```luau
--!strict
local JestGlobals = require(DevPackages.JestGlobals)
local it, expect = JestGlobals.it, JestGlobals.expect
local Curve = require(script.Parent.Curve)
it("xp to level 2 is 100", function() expect(Curve.xpForLevel(1, 100, 1.5)).toBe(100) end)
```
Any API you use (`describe`, `expect`) must be pulled from `JestGlobals` explicitly. TestEZ is the older option many templates still carry (a template repo I saw uses it); Jest Lua is the newer one.

CI without a Studio install: Open Cloud Luau Execution runs a script headlessly in a place. Endpoints under `apis.roblox.com/cloud/v2/universes/{universe_id}/places/{place_id}/luau-execution-session-tasks` (POST to create, GET task and `.../logs` to read), API key auth. Reported limits (from the archived `Roblox/place-ci-cd-demo` README, may be stale): physics does not run, scripts in the place do not auto-run, two concurrent requests per universe. Demo flow: `rojo build` to an .rbxl, upload, execute, read logs. A third-party GitHub Action (roblox-luau-execution-action) wraps it.
```yaml
# .github/workflows/ci.yml (shape only, not run)
steps:
  - uses: actions/checkout@v4
  - run: rokit install && wally install
  - run: stylua --check src
  - run: selene src
  - run: rojo sourcemap default.project.json -o sourcemap.json && luau-lsp analyze --sourcemap=sourcemap.json src
```

Studio testing modes (Test tab):
- Test (F5) with your avatar, Test Here at the camera, Run (F8) without avatar.
- **Server & Clients**: one server plus up to eight clients (docs: 1-2 usually enough); Play/F7 starts, End Session closes all. This is the mode to test remotes, ownership, leaving players and lag.
- Team Test for real collaborators; one at a time.
- **Network Simulator** adds latency, jitter, packet loss; **Device Simulator** and **Controller Emulator** for phone and gamepad; **Player Emulator** for locale/region; Party Simulator for teleport parties.
- Scripted testing services (`StudioDeviceSimulatorService`, `StudioTestService`, `VirtualInput`) are Studio-only and meant for plugins/pipelines.

## Gotchas
- `.spec` files must not ship in the place: `globIgnorePaths` or a separate test project file.
- Jest Lua tests need the engine's module loader; the CLI flow uses `run-in-roblox` (an older tool, check it still works with current Studio) or Luau Execution.
- Rojo overwrites what it syncs; anything you edit in Studio under a synced `$path` is lost. Use `$ignoreUnknownInstances` carefully (defaults false when `$path` is set).
- Wally dependency changes can break types in luau-lsp until `wally-package-types` or a sourcemap refresh runs.
- DevForum CI setup threads exist (Rojo + Wally + TestEZ); I saw titles only.
- Test Team Test teleports in a published place; Studio Test refuses most teleport forms.

## Related
- [[rbx-reusable-game-kit]] — template repo layout these tools support
- [[luau-patterns]] — --!strict and type rules that luau-lsp enforces
- [[networking-and-security]] — what to test with Server & Clients mode
- [[performance]] — MicroProfiler is the perf test, not unit tests
- [[roblox-resources]] — official docs list
- [[eng-testing-for-solo-devs]] — what is worth testing as one person

## Sources (checked 2026-12-03)
- https://rojo.space/docs/v7/ , /project-format/ , /sync-details/
- https://github.com/JohnnyMorganz/StyLua , https://github.com/Kampfkarren/selene , https://github.com/JohnnyMorganz/luau-lsp
- https://github.com/UpliftGames/wally
- https://github.com/rojo-rbx/rokit (search summary), https://create.roblox.com/docs/projects/external-tools
- https://jsdotlua.github.io/jest-lua/
- https://create.roblox.com/docs/cloud/reference/features/luau-execution , https://github.com/Roblox/place-ci-cd-demo (search summary)
- https://create.roblox.com/docs/studio/testing-modes
- https://github.com/thegamerbay/simple-roblox-game (search summary: Rojo, Wally, Aftman, GitHub Actions, TestEZ)
