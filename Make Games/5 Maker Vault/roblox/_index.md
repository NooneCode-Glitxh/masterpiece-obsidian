---
description: 'Index of Roblox reference notes (Luau, networking/security, data, UI, performance, monetization, sources); read first for any Roblox work.'
tags: [roblox, index]
updated: 2026-12-03
---
# Roblox

| Note | What's in it |
|---|---|
| [[luau-patterns]] | --!strict, type syntax, task library, tag pattern, Trove/Promise, table perf, Parallel Luau |
| [[networking-and-security]] | Remote validation skeleton, rate limiting, delivery semantics, exploiter capabilities |
| [[data-and-saving]] | DataStore limits table, ProfileStore flow and warnings, retry rules |
| [[ui-and-feel]] | UI scaling/constraints, mobile thumb zones, tween snippets, input adaptation |
| [[performance]] | MicroProfiler workflow, frame budgets, streaming settings, concrete fixes |
| [[monetization-and-retention]] | ProcessReceipt, passes, paid-random odds + PolicyService, onboarding/retention |
| [[roblox-resources]] | The sources actually read, one line each |
| [[roblox-lessons]] | Bugs from real round-based, clicker and horror games: replication, Touched state machine, spawn races, jumpReach, DataStore; marks what goes in the kit |

Subfolders: [[roblox/genres/_index|genres]] (what makes each Roblox genre fun), [[roblox/growth/_index|growth]] (discovery, metrics, live ops, earning), [[roblox/systems/_index|systems]] (reusable game systems in Luau).

## Recommendations
- Roblox rewards volume: a catalog of many small games can work if each clears a quality floor. Speed and volume win over polish here, with that floor: the core loop must be fun, nothing broken, no scams. Build from reusable kits and templates, ship fast, measure, keep the winners and drop the rest. This applies to Roblox's catalog economy; premium and app work usually needs a higher quality bar.
