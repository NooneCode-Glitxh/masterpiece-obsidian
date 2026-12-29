---
description: 'Base-place template for mass-producing Roblox games: repo layout with shared kit modules (data, receipts, rounds, UI shell, analytics, anti-exploit, settings), how to version and share kits across games with Wally, Rojo and Roblox Packages, and what to customize per game versus keep shared. Read before starting any new game or changing a shared module.'
tags: [roblox, systems]
updated: 2026-12-03
---
# Reusable game kit (base place template)

## Recommendations
- Direction: Roblox tolerates low-effort games in moderation; the aim is a good game, produced fast and repeatedly. So: one base template, drop-in kits, per-game config. A new game is a config and content pass, not a new codebase.
- Every kit has the same contract: `--!strict` module, config table and types at the top, no game-specific names, one small API (`init(config, hooks)` plus verbs), cleanup on player leave.
- Kit code never contains asset ids, product ids, badge ids, place ids, currency names or colours. Those arrive as config.
- Shared fixes flow one way: fix in the kit repo, release a version, bump it in each game. Never hand-edit a kit inside one game.
- Quality bar before a game ships from the template: the priority stack still applies (instant input, saves restore exactly, fewest moving parts). Mass production does not excuse an unsaved-data or unvalidated-remote bug.

## How-to / examples
Template repo layout (Rojo, ties to [[rbx-testing-and-tooling]]):
```
game-template/
  default.project.json
  rokit.toml  wally.toml  stylua.toml  selene.toml
  src/
    shared/
      GameConfig.luau         -- ALL per-game values: ids, names, prices, balance numbers
      Types.luau
    server/
      Main.server.luau        -- boots kits in order, passes GameConfig sections
      Data.luau               -- ProfileStore wrapper + template from GameConfig.data
      Receipts.luau           -- ProcessReceipt router: productId -> handler
      Rounds.server.luau      -- RoundManager + game hooks (optional per genre)
      Analytics.luau          -- thin wrapper over AnalyticsService
      Guard.luau              -- remote validation + rate limit helper
    client/
      Main.client.luau
      UiShell/                -- layers, router, toast/modal slots, settings screen
      Settings.luau           -- local prefs (music, sfx, sensitivity), saved with the profile
  Packages/  ServerPackages/  -- Wally output (gitignored)
```
What each slice is:
1. **Data and saving**: ProfileStore (session-locked), profile template built from `GameConfig.data.template`, kick on load failure, server cache, leave and `BindToClose` saves. Rules and limits in [[data-and-saving]]. Per game: the template fields. Shared: everything else.
2. **Monetization and receipts**: one `ProcessReceipt` assignment in `Receipts.luau` (a game may assign it only once) routing `receipt.ProductId` to handlers registered from config; dedupe by `PurchaseId`; passes re-applied on join; paid-random gate. Details and the correct return values in [[monetization-and-retention]]. Per game: product ids and what each grants.
3. **Rounds/lobby**: `RoundManager` with three hooks ([[rbx-round-and-lobby-system]]). Per game: win condition, map pick, rewards. Omit the file for non-round games.
4. **UI shell**: ScreenGui layers (HUD, menus, modals, toasts), a router, a settings screen, mobile-safe scaling ([[ui-and-feel]], [[rbx-ui-frameworks-and-state]]). Per game: screens, theme tokens (colours, fonts), icons.
5. **Analytics events**: wrap `AnalyticsService` in `Analytics.luau` so event names live in config. Verified signatures:
   - `LogOnboardingFunnelStepEvent(player, step: number, stepName: string, customFields?)`
   - `LogProgressionEvent(player, progressionPathName: string, status: Enum.AnalyticsProgressionType, level: number, levelName: string, customFields?)`
   - `LogEconomyEvent(player, flowType: Enum.AnalyticsEconomyFlowType, currencyType: string, amount: number, endingBalance: number, transactionType: string, itemSku: string, customFields?)`
   - `LogCustomEvent(player, eventName: string, value: number = 1, customFields?)`; limit 100 custom events per game; server only, published games only (not Studio).
   - `LogFunnelStepEvent(player, funnelName, funnelSessionId, step, stepName, customFields?)`.
   Standard events every game sends: funnel steps for first minute (spawned, moved, first action, first reward), progression on level-ups, economy on every currency gain/spend, custom events for session-defining actions. Same names everywhere makes cross-game comparison possible.
6. **Anti-exploit basics**: `Guard.luau` = typed argument check + per-player per-remote rate limit + distance/state checks, the skeleton from [[networking-and-security]] as a function:
```luau
--!strict
local Guard = {}
local last: {[string]: number} = {}
function Guard.rate(player: Player, key: string, minInterval: number): boolean
	local k = `{player.UserId}:{key}`
	local now = os.clock()
	if now - (last[k] or 0) < minInterval then return false end
	last[k] = now
	return true
end
function Guard.forget(player: Player)
	local prefix = `{player.UserId}:`
	for k in last do if string.sub(k, 1, #prefix) == prefix then last[k] = nil end end
end
function Guard.near(player: Player, pos: Vector3, maxDist: number): boolean
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	return root ~= nil and (root.Position - pos).Magnitude <= maxDist
end
return Guard
```
   Also baseline for every game: server owns currency and inventory, no secrets in ReplicatedStorage, remotes list in the game's CLAUDE.md, speed sanity check ([[rbx-character-and-camera]]).
7. **Settings**: music/SFX volumes via `SoundGroup`s ([[rbx-sound-and-atmosphere]]), camera sensitivity, toggles for screen shake and flashing (accessibility, see [[game-onboarding-and-accessibility]]). Stored in the profile under `settings` so they persist; applied on the client at join.

`GameConfig.luau` shape (the per-game surface, everything the kits read):
```luau
--!strict
return {
	name = "Game Name",
	data = { storeName = "PlayerStore_v1", template = { coins = 0, inventory = { stacks = {}, items = {}, equipped = {} }, settings = {} } },
	products = { [0] = { id = 0, grant = "coins", amount = 100 } },   -- fill per game
	passes = {},
	badges = {},
	rounds = { minPlayers = 2, intermission = 15, roundLength = 120, endingLength = 8 },
	progress = { xpBase = 100, xpExponent = 1.5, maxLevel = 50 },
	analytics = { funnel = { "Spawned", "FirstMove", "FirstReward" } },
}
```

Versioning and sharing kits across games:
- **Wally** (package manager, `wally.toml` with `[dependencies]`, `[server-dependencies]`, `[dev-dependencies]`, `scope/name@version`, realm `shared` or `server`, `wally init`, `wally install`): publish each kit as a package, pin versions per game, bump deliberately. This is the cleanest semver path. Whether you can host a private registry was not verified; the public registry is public, so only publish code you are happy to expose, or use git instead.
- **Rojo + git**: keep kits in a `kits/` repo and include it in each game's project file via `$path` (git submodule or subtree) [rule]. Simple, fully offline, no registry, versions are git tags.
- **Roblox Packages** (Studio asset feature): right-click objects, Convert to Package; each copy gets a `PackageLink`; set its `AutoUpdate` property to true so copies update when a place opens in Studio; outdated copies show an Update Available indicator; "Update All" mass-updates chosen places and saves but does not publish them. Permissions: Use & View (cannot edit) or Edit. Limits from the docs: do not delete or move the `PackageLink`, modifying a package copy disables AutoUpdate until you publish or revert, ownership cannot be transferred, scripts in an unmodified package are read-only, nested modified packages must be published before the parent. Good for Studio-only workflows and models with scripts; weaker than git for code review and rollback.
- Recommended default: kits in Rojo git (submodule) or Wally for code, Roblox Packages only for shared models/UI prefabs that have no code you need to diff [rule].
- Release routine per kit: run the Jest/lint CI ([[rbx-testing-and-tooling]]), tag, changelog line, bump in a game, playtest in Server & Clients mode. Auto-updating shipped games without a test pass is how one kit bug becomes fifteen outages, so prefer manual bumps to AutoUpdate on live experiences [rule].

Customize per game vs keep shared:
| Per game | Shared (kit) |
|---|---|
| Name, icon, thumbnail, genre hook, theme tokens | ScreenGui layers, router, toast/modal, settings screen |
| Asset ids, product/pass/badge ids, prices | ProcessReceipt router, dedupe, pass reapply |
| Profile template fields and migrations | ProfileStore wrapper, load/save/kick behaviour |
| Win condition, map list, rewards | Round state loop, timings, replication attributes |
| Item catalog, loot tables, quest list, XP numbers | Inventory ops, trade, roll, quest engine, level curve |
| Enemy configs and attack hooks | NPC brain, pathing, scheduler |
| Mood presets, music, SFX ids | MoodKit, SfxKit |
| Funnel step names, custom events | Analytics wrapper |
| Anti-exploit thresholds | Guard helpers, rate limiting, remote conventions |

## Gotchas
- A game can set `MarketplaceService.ProcessReceipt` only once, and only one script should. Kit receipts must be the single owner, not each feature.
- Wally and Package versions drift silently if you copy a kit "just for this game". The per-game edit belongs in config or a hook; if it does not, upgrade the kit instead.
- The more kits you load, the more every game inherits the worst kit's cost: keep a per-kit idle cost near zero (no loops when unused) and measure ([[performance]]).
- Reskinned clones of other creators' games, or copied catalog art, risk Roblox moderation and make each game feel generic; the template shares code, not look.
- `GameConfig` values that are secrets (none should be) must not live in ReplicatedStorage; keep server-only config under `src/server`.
- Analytics events only work in published games, so test the wiring with a dry-run logger in Studio and verify in the dashboard after a published test.

## Related
- [[rbx-round-and-lobby-system]], [[rbx-combat-and-hitboxes]], [[rbx-npc-ai-and-pathfinding]], [[rbx-inventory-pets-and-items]], [[rbx-quests-and-progression]] — the kits
- [[rbx-testing-and-tooling]] — Rojo, Wally, Rokit, CI that make the template work
- [[data-and-saving]] — Data kit rules
- [[monetization-and-retention]] — Receipts kit rules
- [[finishing-solo-projects]] — scope discipline when producing many games
- [[gl-system-and-core-by-engine]] — boot script and config modules across engines
- [[gl-save-and-load-by-engine]] — the data kit's ProfileStore pattern side by side
- [[gl-economy-by-engine]] — wallet and receipt kit per engine
- [[gl-inventory-and-storage-by-engine]] — inventory module per engine
- [[gl-activities-by-engine]] — quest and daily-reset modules per engine
- [[gl-player-by-engine]] — character and respawn modules per engine
- [[gl-input-by-engine]] — input-adaptive bindings per engine
- [[gl-audio-by-engine]] — SfxKit and music layers per engine

## Sources (checked 2026-12-03)
- https://create.roblox.com/docs/projects/assets/packages
- https://create.roblox.com/docs/reference/engine/classes/AnalyticsService
- https://create.roblox.com/docs/production/analytics/custom-events
- https://github.com/UpliftGames/wally
- https://rojo.space/docs/v7/project-format/
- https://github.com/thegamerbay/simple-roblox-game (search summary only: Rojo + Wally + Aftman + CI starter)
