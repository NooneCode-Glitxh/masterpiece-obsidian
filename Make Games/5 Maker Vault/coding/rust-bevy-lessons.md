---
description: 'Lessons from a real Rust + Bevy 0.20 app: ECS and UI traps, panics from config, eager Option helpers, flaky timing tests, sysinfo first reads, test-harness traps on Windows, shared target folders and disk space. Read before writing or testing Rust or Bevy code.'
tags: [lessons, coding, rust, bevy, testing]
updated: 2026-12-03
---
# Rust and Bevy lessons

Traps hit in a real Rust + Bevy app. Most were not re-run for this note.

## Check every time
- **`then_some(x)` builds x even when the condition is false.** An eager `then_some(Com)` built a value that crashed on null. Use `then(|| x)` when x has a cost or a side effect. Check: clippy plus a grep for `then_some(` with a call inside. 
- **Bevy UI systems that read layout filter on `Changed<ComputedNode>`.** Systems that fit or re-measure UI have to use this filter; unfiltered, they rerun on every layout change they cause. Check: review any system that reads `ComputedNode` for the filter. 
- **Two systems with conflicting queries panic (B0001).** Add `Without<>` filters or split the query. 
- **Some config is a panic, not a toggle.** `ClusterConfig::None` panicked; `NoIndirectDrawing` and single-threaded executors needed care in headless tests. Try any render config change in a headless run first. 
- **`Time<Real>` is clamped.** Long frames are cut, so wall time must come from a wall clock where it matters (timers, tests). 
- **A UI blocker over a button bar eats its clicks.** A blocker node over the bar took its clicks. Check: the overlap check includes invisible pickable nodes. 
- **Drawing helpers have limits.** `Draw::flat` panicked above 40 corners and was wrong on concave shapes at full screen. Split shapes or use a mesh. 
- **Things that bypass change detection must be polled.** Some entities bypass change detection, so their data is read through an accessor each time. 
- **Never `catch_unwind` in app tests.** Let the panic fail the test. 
- **sysinfo's first refresh has no baseline.** Per-program CPU read wrong on the first sample. Use deltas of `accumulated_cpu_time` across two samples. 
- **Timing tests use the wall clock, best of 3.** CPU-clock frame tests hide blocking I/O; single timing runs flake under load (a few speed tests still do). 
- **A planted break must fail for the right reason.** A planted break that shortened an array failed to compile, so the test went red for the wrong reason and proved nothing. Plants change behavior, not types. 
- **Environment tests need a control half.** A test that checks a fallback must also run once with the thing present, or it passes whatever happens. 
- **Script and fixture paths are quoted and checked out cleanly.** `--steps` paths with spaces broke through `Start-Process`; `git archive` with autocrlf corrupted PDF fixtures (mark binaries `-text` in `.gitattributes`). 
- **A shared target folder reuses other worktrees' crates.** Builds picked up stale crates from another branch. One target folder per worktree, or a clean build before verify. 
- **Every cargo command goes through the memory gate, and targets live on the big disk.** The system drive filled up from several worktrees' targets; targets moved to a larger disk. A small script that gates builds by free memory helps. 

## Defaults worth adopting
- Run tests `--headless` by default; do a visible run only when you need to see the window (see [[desktop-apps-lessons]]).

## Related
- [[code-style]] — general code style
- [[perf-first-desktop]] — performance-first rules
- [[windows-gotchas]] — Windows traps for builds and tests
- [[eng-testing-for-solo-devs]] — what tests are worth it
- [[eng-concurrency-mental-models]] — threads, frames and savers
