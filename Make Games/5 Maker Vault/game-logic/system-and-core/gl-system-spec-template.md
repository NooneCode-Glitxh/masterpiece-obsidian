---
description: 'Fill-in template for specifying one game system for a specific game (purpose, owner, data, events, client/server split, feel targets, edge cases, test checklist) plus a filled example: tag conversion in a round-based Roblox game. Read before building or briefing any new system.'
tags: [game-logic, system-and-core, template, spec]
updated: 2026-12-03
---
# System spec template

Use one spec per system per game. Short beats thorough: one page, filled with real numbers or marked TBD. A spec is the brief you hand a coder or agent, and the checklist you test against.

## Recommendations
- Settle tradeoffs in a fixed order: responsiveness, then data safety, then simplicity, then maintainability.
- When several games share one kit, every spec has a "Kit vs game" line (what is shared, what is per-game) and a stated quality floor.
- Server-authoritative: the spec says who is allowed to decide.
- Do not invent numbers: write `TBD (playtest)` rather than a guess, and tag judgment calls `[rule]`.

## How-to / examples
### The template
Copy this block into the game's design notes ([[gl-game-project-note-layout]]).
```
# <System name> spec: <Game>
Category:      economy | activities | inventory-and-storage | save-and-load | system-and-core | player | input | npc | world | visual | audio
Purpose:       one sentence: what the player gets from this
Out of scope:  what it deliberately does not do
Owner:         the single module/script that writes its state (server or process)
Kit vs game:   Roblox only. What comes from the shared kit; what is per game config
Data:          state fields, types, units, who may read, saved? (yes/no, which key)
Events in:     what it listens to (names, payload)
Events out:    what it announces (names, payload)
Client/server: who decides, who displays, which remotes, what is validated
Feel targets:  input-to-feedback ms, animation/sound cues, what must feel instant
Numbers:       tunables with values or TBD, and where they live (config path)
Edge cases:    disconnect, rejoin, death, full inventory, double input, clock change, late join, shutdown
Dependencies:  other systems it calls or needs
Failure mode:  what happens when it errors (fail safe, degrade, kick)
Test checklist: [ ] items, each verifiable by running the game
Done when:     the one observable thing that proves it works
```
### Notes on filling it
- **Owner** must be exactly one thing. Two writers is the root of most state bugs ([[eng-state-and-data-modeling]]).
- **Events** use the bus names in [[gl-system-and-core-design]]; if a name is new, add it to the game's event list.
- **Feel targets** are tested by playing, not by reading code. Name the number ("hit flash within 1 frame") or say TBD.
- **Edge cases** are the part usually skipped; list at least five.
- **Test checklist** items are runnable: "kill the carrier during the grab animation; confirm no double-convert."

### Filled example: Tag conversion, a round-based Roblox game
```
# Tag conversion spec: round-based tag game
Category:      activities (round loop) with player and npc hooks
Purpose:       when an infected player touches a survivor, the survivor becomes infected, so the round escalates until one side wins
Out of scope:  matchmaking, cosmetics, shop, map choice
Owner:         ServerScriptService/Game/TagConversion.luau (only module that sets a player's team)
Kit vs game:   kit: RoundManager state machine, Guard, Wallet, Data. game: conversion rules, spawn points, numbers, infected model
Data:          roundState {phase, endsAt}; role[player] = "survivor" | "infected" | "spectator"; infectedCount: int
               Not saved. Saved separately: totals (conversions made, rounds survived) in the profile
Events in:     TouchHit(infectedPlayer, targetPlayer) from server hit check; RoundStarted; PlayerRemoving
Events out:    Infected(victim, source); RoundEnded(winnerSide); economy payouts via Wallet
Client/server: server decides everything. Client sends no conversion request; it only plays effects on the Infected event
               Hit check runs on server: distance <= TBD studs, line of sight, cooldown per infected player TBD seconds
Feel targets:  victim sees the change within one network round trip (TBD ms); screen flash + sound cue on conversion;
               input never blocked on the server's reply for the infected player's swing animation
Numbers:       conversion cooldown TBD, immunity after spawn TBD, round length TBD, first-infected count TBD
               all in GameConfig.conversion
Edge cases:    victim leaves mid-convert; two infected players tag one survivor in the same frame (convert once);
               last survivor disconnects (infected win, no payout to ghosts); late joiner (spectate or join as infected, config choice);
               last infected player disconnects with 0 left (promote a random survivor); round ends during the conversion animation;
               an infected player teleports/exploits (rate and distance rejected by Guard)
Dependencies:  Rounds (phase), Wallet (rewards), Analytics (funnel + economy events), player respawn handling
Failure mode:  if TagConversion errors, end the round and return players to lobby; never leave a stuck round
Test checklist:
  [ ] 2 clients: tag converts exactly once
  [ ] Two simultaneous tags on the same survivor: one conversion, one reward
  [ ] Victim leaves during conversion: round continues, counts correct
  [ ] 0 infected remaining: promotion fires
  [ ] Last survivor converted: round ends within 1 s, winners paid once
  [ ] Rejoin during the same round: placed per config, no duplicate role
  [ ] Spam the hit remote: rejected by rate limit
Done when:     a full round with 4 real clients plays to a win, rewards pay once each, and a rejoin does not corrupt role counts
```
The numbers are `TBD` on purpose; fill them from a playtest ([[rbx-genre-horror-asymmetric]] covers infection round balance). Use [[game-feel]] hit-timing targets for the feedback.

## Gotchas
- A spec with no owner line gets two scripts that both set `role`.
- Specs that list only the happy path ship exploits.
- Putting numbers in the spec text only: they belong in config too, with a path, so playtests change data not code.

## Related
- [[gl-system-and-core-design]] — events, state machine, config
- [[gl-system-and-core-by-engine]] — where owner and bus live per engine
- [[gl-game-project-note-layout]] — where each spec file goes in a game's notes
- [[gl-activities-design]] — round and event systems
- [[rbx-round-and-lobby-system]] — round state machine kit
- [[rbx-genre-horror-asymmetric]] — infection round design
- [[networking-and-security]] — validating remotes and hit checks
- [[rbx-reusable-game-kit]] — what is kit vs per-game
- [[gl-npc-design]] — AI threat pacing for chasers
- [[gl-player-design]] — role, team and respawn state
