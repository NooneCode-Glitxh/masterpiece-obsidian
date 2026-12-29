---
description: 'Engine-independent core architecture: boot and bootstrap, game state machine, scene flow, service locator vs singleton vs dependency injection, event bus, update order, config tables, debug tools, logging, pause and settings. Read before structuring a new game or adding a global system.'
tags: [game-logic, system-and-core, architecture, state-machine, event-bus]
updated: 2026-12-03
---
# System and core design (engine-independent)

## Recommendations
- Trade-off order: keep input and frames responsive, protect data, keep the core simple (fewest moving parts), then maintainability. A core layer that adds a framework for its own sake loses on rule 3 ([[eng-simplicity-and-coupling]]).
- Roblox games are mass-produced ("slop can be allowed... just not like crazy amounts"): the core (boot order, config, logging, guard) is the shared kit; per game you change config and content. Floor: strict typing, validated remotes, clean boot, no per-frame allocations in hot paths.
- Server-authoritative multiplayer: the core knows which side it runs on and boots different sets.
- Outside Roblox the full bar applies: a headless boot check in CI ([[godot-testing-and-ci]]).

## What the system is responsible for
Starting the game in a known order, owning the top-level state (boot, menu, loading, playing, paused, game over), moving between scenes or levels, giving systems a way to find and talk to each other without tangling, and providing the plumbing every system uses: config, logging, debug, settings. It owns no gameplay rules.

## Sub-parts
- **Boot and bootstrap.** One entry point creates services in dependency order, loads config, then the save ([[gl-save-and-load-design]]), then enters the first state. Unity uses a bootstrap scene, Godot autoloads, Roblox a `Main` script that requires kits in order.
- **Game state machine.** One state at a time, explicit transitions, enter/exit hooks. Gameplay Programming Patterns: a finite state machine replaces flag soup so invalid combinations cannot exist; concurrent machines avoid state explosion, hierarchical machines share behavior, a pushdown stack gives "return to previous" (pause over play) ([State](https://gameprogrammingpatterns.com/state.html)). Round state on Roblox: [[rbx-round-and-lobby-system]].
- **Scene and level flow.** Load, transition, unload. Keep persistent services outside the scenes they serve. Loading under ~3 seconds can use a plain loading screen; longer needs background loading (Godot docs advice).
- **Service locator vs singleton vs dependency injection.**
  - Singleton: easy global access, hidden dependencies, hard to test.
  - Service locator: global lookup through an interface; swappable providers and a "null service" for tests; still hides dependencies and needs setup order ([Service Locator](https://gameprogrammingpatterns.com/service-locator.html)).
  - Dependency injection: pass what you need in the constructor; most testable, a little more wiring.
  - [rule] For a solo dev: explicit passing for small systems, a handful of well-named global services (config, events, save, log), no more. Autoload test and static alternatives in [[godot-project-architecture]]; Unity sprawl in [[unity-architecture-patterns]].
- **Event bus.** Decouples emitters from listeners. Gameplay Programming Patterns' event queue notes: handlers that send events cause loops, events go stale (carry the data they need), a central bus acts like a global variable, and a queue adds ordering lag ([Event Queue](https://gameprogrammingpatterns.com/event-queue.html)). [rule] Use direct signals for tight pairs, a small named bus for cross-system facts ("currency_changed", "activity_completed").
- **Tick and update order.** Fixed-step logic with variable render. A fixed step keeps physics and AI stable; cap catch-up steps so a slow frame slows the game instead of freezing it ([Game Loop](https://gameprogrammingpatterns.com/game-loop.html)). Define a documented order: input, simulation, then presentation ([[math-numerical-gotchas-and-fixed-timestep]]).
- **Config and data tables.** Prices, drop weights, quest lists, balance numbers live in data, not code; one loader validates them on boot ([[gl-economy-design]], [[gl-inventory-and-storage-design]]).
- **Debug tools and cheats.** Dev-only console, give-item, set-state, time scale, god mode, skip. Built into the core so every system registers commands; stripped or gated in release builds. [rule] Cheats must be impossible for a normal player on online games (server checks an allow-list of user ids).
- **Logging.** Levels, tags per system, one function, optional file sink. Errors always logged with context. Economy and save events always logged.
- **Pause.** Define what stops (simulation, timers, animation) and what continues (UI, audio, input to the menu). In multiplayer, "pause" is a menu only.
- **Settings.** Volumes, sensitivity, keybinds, accessibility; separate store from game state ([[gl-save-and-load-design]]); apply on boot, change live.

## Data shapes
```
GameState  enum { Boot, Menu, Loading, Playing, Paused, GameOver }     -- owner: core, server-owned in online games
Services   { config, events, save, log, settings }                     -- created at boot, immutable references
Config     { economy{...}, items{...}, activities{...} }               -- shared, read-only, validated
Event      { name, payload }                                          -- in-memory only, never saved
```
- State lives with one owner; clients receive state changes, they do not set them.
- Never store derived state in two places ([[eng-state-and-data-modeling]]).

## Design rules
1. Boot order is code you can read in one screen.
2. Every service has a null or fake version for tests and headless runs.
3. No hidden cross-calls: a system either gets its dependencies handed in, or announces facts on the bus.
4. Config is validated at load; a bad number fails the boot loudly in dev, falls back loudly in release.
5. Transitions are the only place state changes; log each one.
6. Cleanup is symmetric with setup: everything created on enter is released on exit ([[luau-patterns]] for Roblox cleanup).
7. Measure before optimizing the loop ([[eng-measure-first-performance]]).

## Pitfalls and common bugs
- Singletons initialized in a different order per scene, so a service is `null` on some paths.
- Event handler emitting an event that triggers itself.
- Listeners never removed, leaking and double firing after scene reload.
- State changed from two places (a menu and a timer), producing impossible states.
- Spiral of death: update takes longer than the step.
- Pause that stops UI too, so the player cannot unpause.
- Dev cheat commands shipped in release.
- Config in code, so every balance tweak is a rebuild and a risk.
- Error logs flooding every frame and costing more than the bug.

## How it plugs into other systems
Core is the root all others hang from: it calls `serialize`/`restore` ([[gl-save-and-load-design]]), hosts the config for economy, inventory and activities, relays input contexts ([[gl-input-design]]), swaps world scenes ([[gl-world-design]]), starts audio and visual managers ([[gl-audio-design]], [[gl-visual-design]]), and tells the player system when to spawn ([[gl-player-design]]). Per-game wiring: [[gl-game-project-note-layout]]; per-system specs: [[gl-system-spec-template]].

## Checklist
- [ ] One entry point, boot order readable.
- [ ] State machine with logged transitions.
- [ ] A few named services only; null versions exist.
- [ ] Event bus is small and named; no emit-inside-handler.
- [ ] Fixed step with a catch-up cap.
- [ ] Config validated at boot; no balance numbers in code.
- [ ] Debug tools gated in release.
- [ ] Logging tagged and rate-limited.
- [ ] Pause semantics written down.
- [ ] Settings separate from saves.

## Related
- [[gl-system-and-core-by-engine]] — Roblox, Godot 4, Unity 6 wiring
- [[gl-system-spec-template]] — spec any system on this foundation
- [[gl-game-project-note-layout]] — folders for one game
- [[gl-save-and-load-design]] — boot-time load, quit-time save
- [[gl-economy-design]] — config tables
- [[gl-activities-design]] — event bus consumers
- [[eng-simplicity-and-coupling]] — how many services is too many
- [[eng-failure-and-resilience]] — fail fast vs degrade
- [[godot-project-architecture]] — autoload rules
- [[unity-architecture-patterns]] — bootstrap scene
- [[rbx-reusable-game-kit]] — the shared core on Roblox
- [[rbx-round-and-lobby-system]] — server round state machine

## Sources
- Game Programming Patterns, State: https://gameprogrammingpatterns.com/state.html
- Game Programming Patterns, Service Locator: https://gameprogrammingpatterns.com/service-locator.html
- Game Programming Patterns, Event Queue: https://gameprogrammingpatterns.com/event-queue.html
- Game Programming Patterns, Game Loop: https://gameprogrammingpatterns.com/game-loop.html
