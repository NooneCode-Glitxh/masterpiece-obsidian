---
description: 'Engine-independent design of activities: quests, minigames, timed events, daily and weekly tasks, achievements, side activities and session pacing, with data shapes, rules, pitfalls and a checklist. Read before adding anything the player does for a goal or reward.'
tags: [game-logic, activities, quests, achievements, pacing]
updated: 2026-12-03
---
# Activities design (engine-independent)

## Recommendations
- Roblox games are mass-produced ("slop can be allowed... just not like crazy amounts"). Activities are config-driven: the kit runs quests, dailies and badges; each game supplies the list. Floor: progress saves exactly, rewards pay once, nothing is client-trusted.
- Fun inside the first 5 minutes of joining (Roblox onboarding guidance, in [[monetization-and-retention]]).
- Server-authoritative: the server counts progress and grants rewards.
- Outside Roblox the full bar applies: no grind padding, no dead time.

## What the system is responsible for
Giving the player something to do next, tracking progress toward it, and paying out when done. It owns activity definitions, per-player progress, completion and claim state, and the reset schedule. Payout goes through the economy ([[gl-economy-design]]); unlock gates read player level or flags ([[gl-player-design]]).

## Sub-parts
- **Quests.** A definition (`id`, objectives, rewards, prerequisites) plus per-player state. Objectives are event-driven: the game emits `kill`, `collect`, `visit`, and the quest system listens; it never polls. See [[rbx-quests-and-progression]] for the Roblox kit shape.
- **Minigames and rounds.** A bounded loop with start, rules, end, payout (`[[rbx-round-and-lobby-system]]`, [[genre-social-deduction-party]]).
- **Timed events.** Live-ops windows with their own currency and shop ([[rbx-live-ops-and-updates]]). Event currency stays walled off ([[gl-economy-design]]).
- **Dailies and weeklies.** Reset on a fixed clock (UTC), small reward, streak optional. Streaks punish missed days; [rule] prefer a grace day or a non-decaying counter, since loss-aversion hooks feel manipulative ([[reward-schedules-and-gambling-ethics]]).
- **Achievements and badges.** Permanent, one-shot, retroactive-friendly. Roblox badges via BadgeService (see by-engine note).
- **Side activities.** Optional loops (fishing, collecting) that give a break from the main loop.
- **Session pacing.** The shape of one sitting: a hook in the first minutes, a mid-session goal, a clean stopping point. Target short, medium and long goals visible at once ([[player-motivation-sdt-and-play-styles]]).

## Data shapes
```
ActivityDef   { id, kind, objectives[{event, target, count}], reward{currency, amount, items}, requires{level, flags}, repeat{none|daily|weekly}, ttl }
ActivityState { id, progress[], status: locked|active|complete|claimed, startedAt, lastResetDay }
```
- Definitions: config, shared, read-only. State: server-owned, saved in the profile ([[gl-save-and-load-design]]).
- Client gets a display copy (name, progress, timer). Claim is a server call that checks `status == complete` then flips to `claimed` and pays in one step.
- Store the reset day as an integer day number, not a timestamp comparison done on the client ([[eng-state-and-data-modeling]]).

## Design rules
1. **Every objective maps to one event name.** Add a new activity by writing data, not code. [rule]
2. **Progress counters, not booleans.** "Kill 20" saves as 12/20 so a rejoin keeps it.
3. **Pay once.** Mark `claimed` in the same save-visible step as the payout; a crash between must fail safe (replay claim yields nothing).
4. **Time is server time.** Day math in UTC; never trust client clocks (see [[rbx-quests-and-progression]] for the UTC day approach).
5. **Rewards go through the economy.** Tune with the expected-value method: reward per minute of play should sit beside your other faucets ([[gl-economy-design]]).
6. **Pace in layers:** seconds (feedback), minutes (a goal), session (a chapter), days (a streak or event). Missing a layer is the usual "why do I keep playing" gap.
7. **Intrinsic first.** Rewards on top of fun, not instead of it; overjustification is real ([[player-motivation-sdt-and-play-styles]]).
8. **Limited-time content needs a catch-up path** so late joiners do not feel punished. [rule]
9. **Badges.** Roblox allows 5 free badge creations per 24 hours per game and charges 100 Robux beyond that (docs), so plan the badge list before bulk-creating.

## Pitfalls and common bugs
- Polling quests every frame instead of reacting to events.
- Progress counted on the client; exploit sets it to 9999.
- Daily reset using the player's local date, so changing the system clock re-arms it.
- Reward granted but state not saved before the player leaves, so it can be claimed again after reload.
- Quest prerequisites forming a cycle; no one can ever unlock them.
- Objective events firing twice (double connection after respawn), double-counting.
- Event content with no end handling: players mid-quest when the event closes.
- Achievements granted on load for things already done, flooding toasts (batch them).

## How it plugs into other systems
- Listens on the event bus from [[gl-system-and-core-design]]; emits `activity_completed`.
- Pays through the wallet and inventory ([[gl-economy-design]], [[gl-inventory-and-storage-design]]).
- Saved with the profile ([[gl-save-and-load-design]]).
- Round-based minigames depend on world and spawn systems ([[gl-world-design]]); NPC quest givers use [[gl-npc-design]]; UI toasts and tracker use [[gl-visual-design]] and [[gl-audio-design]] for feedback.
- Genre shape: [[genre-rpg-progression]], [[genre-roguelike]], [[genre-horror]].

## Checklist
- [ ] Activity list is data; adding one needs no new code.
- [ ] Progress is event-driven, server-counted, saved.
- [ ] Claim is idempotent.
- [ ] Reset uses UTC day number.
- [ ] Rewards priced against other faucets.
- [ ] A visible short, medium and long goal exists.
- [ ] Late-joiner and event-end cases handled.
- [ ] Toasts are batched and skippable.

## Related
- [[gl-activities-by-engine]] — implementation for Roblox, Godot 4, Unity 6
- [[gl-economy-design]] — pays the rewards
- [[gl-system-and-core-design]] — event bus the objectives listen on
- [[gl-save-and-load-design]] — progress persistence
- [[gl-inventory-and-storage-design]] — item rewards
- [[rbx-quests-and-progression]] — Roblox quest and daily kit
- [[rbx-round-and-lobby-system]] — round minigames
- [[rbx-live-ops-and-updates]] — events and updates
- [[rbx-reusable-game-kit]] — shared ProgressKit
- [[genre-rpg-progression]] — leveling and unlock pacing
- [[player-motivation-sdt-and-play-styles]] — why goals motivate
- [[reward-schedules-and-gambling-ethics]] — streak and variable-reward lines
- [[game-metrics-that-matter]] — retention numbers to watch

## Sources
- Roblox badges: https://create.roblox.com/docs/production/publishing/badges
- Roblox Balance virtual economies: https://create.roblox.com/docs/production/game-design/balance-virtual-economies
