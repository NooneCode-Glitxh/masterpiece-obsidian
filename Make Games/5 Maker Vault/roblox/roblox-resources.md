---
description: 'Best Roblox sources actually read, one line each on why; read to find the authoritative page for a topic before searching the web.'
tags: [roblox]
updated: 2026-12-03
---
# Resources

## Recommendations
- Check the Creator Docs page for the exact API/limit before coding; docs change, notes here are a 2026-12-03 snapshot.
- Prefer ProfileStore over DataStore2/hand-rolled saves; prefer Sleitnick RbxUtil modules over reinventing signals/troves.

## How-to / examples
Official docs (create.roblox.com/docs):
- `/scripting/security/security-tactics` - threat-model questions, never-trust-client list. Read for any remote.
- `/scripting/events/remote` - exact argument restrictions and delivery guarantees for all three remote types.
- `/cloud-services/data-stores/error-codes-and-limits` - the budget formulas and size limits.
- `/cloud-services/data-stores/best-practices` - retry/jitter, UpdateAsync vs SetAsync, key design.
- `/luau/type-checking` - strict modes and type syntax with examples.
- `/studio/microprofiler` - shortcuts, bar colors, `debug.profilebegin`.
- `/workspace/streaming` - every streaming property with recommended values.
- `/performance-optimization/improve` - checklist of concrete engine-side fixes.
- `/scripting/luau/parallel-luau` - Actors, thread-safety levels, message passing.
- `/ui/size-modifiers`, `/ui/position-and-size`, `/production/publishing/adaptive-design` - UI scaling, mobile zones, input adaptation.
- `/production/monetization/*`, `/reference/engine/classes/MarketplaceService`, `PolicyService` - purchases, receipts, random-item odds rules.
- `/production/game-design/onboarding`, `/production/analytics/retention` - FTUE and D1/D7 guidance.

Community libraries:
- https://madstudioroblox.github.io/ProfileStore/ - session-locked player data; API page lists every signal/method and warning.
- https://github.com/Sleitnick/RbxUtil - 31 Wally modules (Dec 2026) (Trove, Signal, Comm, Net, TypedRemote, Timer, Spring, Shake...); docs at https://sleitnick.github.io/RbxUtil/api/Trove.
- https://eryn.io/roblox-lua-promise/docs/WhyUsePromises - Promise error/cancellation semantics.
- https://github.com/ffrostfall/ByteNet - buffer-based networking; README has no code or benchmarks (docs site not read).
- https://luau.org/performance - interpreter-level performance rules for table/method/closure code.

## Gotchas
- DevForum threads appeared in search results (remote rate limiting, UI tips) but only as snippets; treat as anecdotal until a thread is opened and read.

## Related
- [[luau-patterns]] — RbxUtil modules applied
- [[data-and-saving]] — ProfileStore and DataStore docs applied
- [[monetization-and-retention]] — ProcessReceipt and PolicyService pages applied
- [[game-dev-resources]] — sibling source list for Godot, Unity and game feel

## Sources
- All URLs listed above were fetched on 2026-12-03 (except where noted in Gotchas).

Related: [[roblox/_index]]
