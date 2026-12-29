---
description: 'Roblox bugs and Studio MCP traps from round-based, clicker and horror games: stale module caches that fake test results, Touched paying out three times, CharacterAdded teleport races, rounds that never end, anti-cheat snapping server teleports, impossible obby jumps, DataStore boot crashes, gsub edit traps, store-asset rules. Says which fixes belong in the reusable kit. Read before building or testing any Roblox game.'
tags: [lessons, roblox, luau, studio-mcp, testing, kit]
updated: 2026-12-03
---
# Roblox lessons

Bugs from real Roblox games and the Studio MCP traps that hid them. When games are made in quantity, a fix marked **Kit** goes into [[rbx-reusable-game-kit]] once and every later game gets it free.

## Check every time
- **Verify server state through real replication, never a command-bar `require`.** Symptom: leaderstats said 6000 while a command-bar read of the economy service said 0; a working damage loop looked broken. Cause: `execute_luau` does not share the running server's module cache, and edit-mode `require` caches by instance, so an edited ModuleScript (and its `Config`) comes back stale; the lobby was rebuilt at the old centre this way. Fix: test through leaderstats, remotes or dev commands inside the live server; to run an edited module, clone it, require the clone, destroy it. Check: a kit dev command that prints live service state from inside the server. Kit.
- **`Touched` is not a state machine; award on a state change, never a debounce.** Symptom: one obby finish paid out three times. Cause: Touched fires continuously while a character rests on a part; a short debounce only slowed duplicates. Fix: finishing clears `activeObby`, so later touches fail the ownership check; zones use a 5 Hz distance sweep instead of Touched. Check: a test that parks a character on the finish pad for 3 s and asserts one award. Kit (zone and reward module).
- **Never teleport from `CharacterAdded`; position from a monitor loop once the humanoid is alive.** Symptom: the post-death return landed at the plaza. Cause: CharacterAdded fires before the engine's own spawn placement, which wins. Teleporting onto an overlapping part also fires no Touched (drop in from above). Kit (spawn and return helper).
- **A round ends when its win condition is true by any path, checked every second.** Symptom: an empty-survivor round ran its full timer. Cause: the win check lived only in the conversion callback, so 0 survivors reached another way (a lone first tagger from a roster of 1) never ended it. Fix: the countdown abort predicate is `roundOverEarly or #survivorsAlive() == 0`, checked each second. Check: solo run with MIN_PLAYERS 1 must end about 2 s after survivors hit 0. Kit (round state machine).
- **Server teleports tell the anti-cheat first.** The game loop's teleports exceeded the anti-cheat's per-second distance limit and would have been snapped back. Fix: every server teleport calls `AntiCheat.notePosition` first. Check: a round-start test that asserts nobody is snapped back. Kit (anti-exploit plus teleport helper as one API).
- **Jump gaps come from jump physics, never by eye.** Symptom: a validator found dozens of impossible jumps and several overlapping platforms across a dozen obbies. Cause: gaps assumed far more flat reach than the real jump, and lateral drift was added on top of the forward gap. Fix: `Config.jumpReach(deltaH)`, rise chosen first, distance split into components, a `JUMP_SAFETY` factor below 1 and a `MIN_EDGE_GAP`; hazards sit in gaps, not on platforms. Check: the course validator (0 impossible, 0 overlapping) after every map build. Kit (`jumpReach` and the validator).
- **Acquire the DataStore lazily inside pcall.** Symptom: the server failed to boot. Cause: `DataStoreService:GetDataStore()` at module scope throws in an unpublished place and took `Main` down. Fix: lazy acquire; MEMORY MODE when unpublished. Kit (data module).
- **Animate Motor6D by writing `Transform` after the Character render step, never `C0`.** Symptom: the hit animation did nothing while damage still landed. Cause: the server write to `C0` failed and the play function returned early without erroring. Fix: write `Transform` from a render step bound after `RenderPriority.Character`, on every client. Sampling from an async coroutine reads 0 and leads to a wrong conclusion.
- **A bar that shows predicted progress never moves backward.** Symptom: a boss health bar rewound at a commit. Cause: an under-prediction only holds while the rate is steady. Fix: a monotonic `displayFloor` reset only on spawn; verify over many samples with a forced upward correction. Kit (predicted-bar widget).
- **Lobby and map geometry derive from one centre constant.** Support trusses used absolute world coordinates and were right only by luck at one lobby position. Fix: everything from `Config.LOBBY_CENTER`.
- **Code edits by exact-string find and replace, never lazy patterns.** A lazy `.-		end
` gsub cut a block at its first inner `end` and broke a UI script ("Expected <eof>"); `src:gsub(pat, other:gsub(...))` silently replaced nothing (wrap the inner call in parentheses); `%` in replacements must be doubled. Check: boot and read the console after every scripted edit.
- **Screenshot after every blind placement.** Inserted arcade machines faced the wall; a stair handrail sloped the wrong way; a SpawnLocation floated 1 stud; the containment box had corner gaps.
- **Store assets: insert to `ServerStorage.Staging`, audit, strip scripts, clone in the builder with a procedural fallback; never third-party IP.** Use assets from the store, never rip them from other games; take their ideas, not their assets. Log each asset (source, licence, id) in an assets file. Kit (asset staging helper).
- **Verify with real multiple clients before calling multiplayer done.** Chase, hit detection, trading, death, disconnect and late join were verified on a single client only. Check: Studio Test, Clients and Servers with 2+ players (for an asymmetric game: one hunter and two survivors).
- **Studio facts that are not scriptable:** `Lighting.Technology` and `Players.MaxPlayers` must be set by hand; external animation ids failed on ownership permissions in an unpublished place (procedural bone animation is the fallback); `Model:ScaleTo` on an imported rig must be relative to its authored scale; a UDim2 equality check gave a false negative (enumerate children instead).
- **Register the Roblox Studio MCP at user scope.** If it is registered only for some folders, a new project folder silently has no Studio connection. Restart the session after adding an MCP server.

## Defaults worth setting
- Lobby. A chaotic lobby reads as a party, not a game; a coherent, themed one reads better: a calm themed plaza, no bounce pads, dance floors or colour cycling.
- Cosmetics and weapons come from crates only; upgrades are direct-buy and capped so nobody is overpowered (see [[gl-economy-lessons]]).
- Crate UI. Follow a familiar crate-opening pattern: each box shows its items and odds before Open, a 5-item spinner with rarity colours, a claim screen. No coins as crate items.
- Real assets, not primitive shapes, for buildings and water; interiors follow real-world rules.
- Dev controls. A dev panel to enter as either role, kept out of the way so it does not cover the shop (a collapsed corner pill). Kit: a dev service gated to the owner and Studio, inert in production.
- Round start needs enough players: a MIN_PLAYERS of a few players for a tag game.

## Related
- [[rbx-reusable-game-kit]] — where every "Kit" fix goes
- [[rbx-testing-and-tooling]] — Studio MCP and test setup
- [[rbx-round-and-lobby-system]] — round state machine
- [[luau-patterns]] — strict Luau patterns
- [[data-and-saving]] — DataStore and session locks
- [[networking-and-security]] — server authority and remotes
- [[rbx-genre-obby]] — obby design the jump rule feeds
- [[gl-economy-lessons]] — payouts, crates and upgrade balance

