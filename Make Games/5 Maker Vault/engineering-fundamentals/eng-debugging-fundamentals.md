---
description: 'Debugging as a method: reproduce, hypothesize, bisect, minimal repro, logging vs tracing, heisenbugs, what to do when stuck. Read when something is broken and the cause is unknown, or before adding logs and prints.'
tags: [engineering-fundamentals]
updated: 2026-12-03
---
# Debugging fundamentals

A language-agnostic debugging method: reproduce, gather evidence, find the root cause, fix at the source, verify end to end, log it. This note is the toolbox behind that method.

## How-to / examples
### The loop
1. Reproduce reliably. If you cannot, build a way (fixed seed, recorded input, slowed timing) before changing code.
2. Observe: what exactly happened vs expected? Read the first error, not the count (one early failure can cascade into dozens).
3. Hypothesize one cause that predicts what you will see.
4. Test the hypothesis with a cheap experiment that can disprove it.
5. Fix the root cause; re-run the original repro; add a test or check so it stays fixed.
6. Write down cause and fix (in the project notes).
Change one thing at a time. Two changes at once teaches nothing.

### Check what is actually running first
A "fix that did not work" is often a stale build, wrong binary, old plugin copy in the host's scan folder, cached asset, or wrong config. Log the build id/hash at startup and compare the file timestamp before debugging further.

### Bisect: halve the search space
- Code: `git bisect` finds the first bad commit in about log2(N) tests. 
```sh
git bisect start HEAD v1.2 --     # HEAD bad, v1.2 good
git bisect run ./test.sh          # exit 0 = good, 1-127 (not 125) = bad, 125 = skip, >127 aborts
git bisect reset
```
Make the script `make || exit 125` first so unbuildable commits are skipped, not marked bad.
- Data/input: delete half the input; does it still fail? Repeat. 
- Config/mods: disable half the Fabric mods, half the plugins, half the scene nodes. This finds mod conflicts and render-compat problems fast ([[render-compat-sodium-iris]]).
- Time/place: add a print at the middle of the pipeline to learn which half holds the bug.

### Minimal repro
Strip the failing case until removing anything makes it pass. The result is (a) the cause, usually, and (b) a test case. A 20-line repro is also what you send to a library author or a forum. Done well, the bug often becomes obvious during the shrinking.

### Logging vs tracing vs debugger
- Debugger: best for "what is the state at this point" in a deterministic, single-threaded spot. Pauses change timing, so it can hide races.
- Logs: best for sequences, other people's machines and bugs you cannot attach to. Log decisions and inputs, not noise: timestamp, component, ids, the values that drove a branch. Log levels so verbose mode is off by default (a log call in a hot loop is a performance bug, [[eng-measure-first-performance]]).
- Tracing/profiling: best for "where did the time go" and cross-thread timing. Use spans with durations, not just lines.
- Crash reports: collect them for users ([[crash-reports-and-local-logs]]); the `crash-check` skill reads them automatically.
- Never log secrets (tokens, `.env` values).

### Heisenbugs (changes when observed)
Usual causes: race conditions (adding a print shifts timing), uninitialized or stale memory, optimization differences (works in Debug, fails in Release), dependence on timing or frame rate.
- Capture without disturbing: ring-buffer log in memory, dump on failure; atomic counters.
- Make timing deterministic: fixed timestep, seeded random, single thread, then reintroduce concurrency ([[eng-concurrency-mental-models]]).
- Run the Release build with symbols, stress it (loop 1,000 times, run under load).
- Repeat until it fails, then freeze the failing seed or input as a test.

### Stuck? 
- Explain the problem out loud, line by line, to someone (rubber duck): your assumptions show up.
- List what you assume is true and check each (the file is the one you edited; the function is called; the value is not null).
- Take a break; look at the diff since it last worked; search the exact error text.
- Question the tool before the code: wrong SDK version, stale cache, mismatched dependency versions. Read the exact pinned version's docs, not memory.

## Gotchas
- Theory presented as cause: say "likely" until a test confirms.
- Fixing the symptom where it surfaces rather than where it starts (null check at the crash vs. why it is null).
- Adding retries/sleeps to "fix" a race hides it ([[eng-failure-and-resilience]]).
- A passing test does not prove a property holds; it only shows one run did.
- Bisect needs a repeatable good/bad check; make the check automated first.

## Related
- [[eng-testing-for-solo-devs]] — turn the repro into a test
- [[eng-concurrency-mental-models]] — the usual heisenbug source
- [[crash-reports-and-local-logs]] — logs and crash dumps for desktop apps
- [[windows-gotchas]] — shell and tool traps that look like code bugs
- [[eng-simplicity-and-coupling]] — fewer moving parts to suspect
- [[thinking-problem-solving-moves]] — rubber-ducking and divide-and-conquer as general moves

## Sources
- https://git-scm.com/docs/git-bisect (commands and exit codes; checked 2026-12-03)
- https://danluu.com/testing/ (checked 2026-12-03)
- Scientific-method loop, minimal repro, rubber duck: standard practice, not tied to one source.
