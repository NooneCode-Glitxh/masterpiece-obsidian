---
description: 'Index of the Engineering Fundamentals category: language-agnostic principles (latency budgets, state modeling, concurrency, failure handling, simplicity, debugging, testing, performance) that apply to every project. Pull from here whenever a general design or "how should this behave" topic comes up.'
tags: [engineering-fundamentals, index]
updated: 2026-12-03
---
# Engineering fundamentals

Stack-independent ideas, each with examples in C#, Java, GDScript, Luau, JS, C++ and Python. Stack-specific notes live in coding, desktop-apps, audio-plugins, game-dev, minecraft, roblox. Start here when the question is "how should this work" rather than "how do I do it in X".

| Note | What's in it |
|---|---|
| [[eng-latency-numbers-and-budgets]] | The classic latency table (cache to network), human thresholds, frame and audio-buffer budgets as arithmetic, how to turn a target into a per-stage budget. Read before deciding what is "fast enough". |
| [[eng-state-and-data-modeling]] | Single source of truth, stored vs derived, ids over copies, illegal states unrepresentable, parse at the boundary, persistent vs session vs transient, schema versions. Read before designing any data structure or save format. |
| [[eng-concurrency-mental-models]] | Threads vs async vs message passing, the one-owner rule per stack (WPF, JUCE, Godot, Luau, Node, Fabric), what a race is (incl. yields), locks last, idempotency. Read before touching threads, async or callbacks. |
| [[eng-failure-and-resilience]] | Fail fast vs degrade, timeouts everywhere, retries with backoff and jitter and budgets, load shedding, crash-only recovery, the power-dies-now test. Read before any network call, file write, bot or updater. |
| [[eng-simplicity-and-coupling]] | Deep modules, information hiding, coupling and cohesion, YAGNI costs, rule of three, Chesterton's fence, deleting code. Read before adding an abstraction, setting or dependency. |
| [[eng-debugging-fundamentals]] | Reproduce-hypothesize-test loop, git bisect and input bisecting, minimal repro, logs vs tracing vs debugger, heisenbugs. Read when the cause is unknown. |
| [[eng-testing-for-solo-devs]] | What to test by risk, round-trip and golden tests, property tests and fuzzing, smoke tests, verify scripts that can fail, forcing failure paths. Read before writing tests or a verify script. |
| [[eng-measure-first-performance]] | Measure-first procedure, profilers per stack, Amdahl, percentiles and coordinated omission, big-O in practice, locality, batching, caching and invalidation. Read before optimizing or adding a cache. |
