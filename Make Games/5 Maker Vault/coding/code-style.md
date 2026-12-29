---
description: 'A sensible priority order for code trade-offs (responsiveness, stability, simplicity) and style rules. Read before writing code when trade-offs matter.'
tags: [coding]
updated: 2026-12-03
---
# Code style

Related: [[perf-first-desktop]], [[safe-persistence]], [[windows-gotchas]].

## Recommendations
A reasonable default order when goals conflict:
1. Responsiveness: quick startup and immediate input feedback; keep slow work off the UI and audio threads.
2. Data safety: state survives restarts, saves restore exactly, and a failure leaves existing data intact.
3. Simplicity: the fewest moving parts that solve the whole problem; add an abstraction or dependency only once it clearly pays for itself.
4. Maintainability, with feature breadth last.
- Keep UI string literals ASCII unless the build forces UTF-8; leave emoji out of UI and docs.

## How-to / examples
- Latency rules -> [[perf-first-desktop]]. Save rules -> [[safe-persistence]]. Shell/path traps -> [[windows-gotchas]].

## Gotchas


## Related
- [[responsiveness-and-latency]] — the latency budgets behind responsiveness first
- [[scenarios-and-states]] — how saves, errors and restores should feel to the user
- [[coding-resources]] — official pages behind each rule
- [[eng-simplicity-and-coupling]] — deep modules and YAGNI behind simplicity first
- [[eng-failure-and-resilience]] — what stability means when things fail

## Sources
- Editorial defaults for solo desktop and game work; adjust the order to your project.
