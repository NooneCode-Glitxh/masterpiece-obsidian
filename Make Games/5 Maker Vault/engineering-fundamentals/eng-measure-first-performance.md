---
description: 'Performance fundamentals for any stack: measure before changing, Amdahl limits, percentiles and tail latency, big-O in practice, data locality, caching and invalidation, batching. Read before optimizing anything or adding a cache.'
tags: [engineering-fundamentals]
updated: 2026-12-03
---
# Measure-first performance

Responsiveness comes first. The way to get it is to find the one slow thing and fix that, not to sprinkle cleverness.

## How-to / examples
### The procedure
1. Define the target with a number and percentile ([[eng-latency-numbers-and-budgets]]).
2. Measure the real scenario on a Release build, on realistic data, warm and cold.
3. Find the biggest cost with a profiler; do not guess. Programmers are reliably wrong about where time goes.
4. Change one thing; re-measure; keep it only if the number moved.
5. Stop when the budget is met. Record the before/after in the project notes.

### Profilers by stack
| Stack | Start with |
|---|---|
| C# / WPF | Visual Studio Profiler or `dotnet-trace`, `Stopwatch` at boundaries |
| JS / Electron / web | DevTools Performance tab; `node --cpu-prof` ([[perf-first-desktop]]) |
| Godot | built-in Profiler and Monitors; Visual Profiler for GPU |
| Roblox | MicroProfiler (Ctrl+F6), Script Performance; see [[performance]] |
| JUCE | time `processBlock` against the buffer period; no allocation or locks inside |
| Python | `cProfile`, `py-spy` for a running process |
| Minecraft mods | Spark profiler; check client vs server tick |
Names here are well-known tools, not re-verified for the current versions.

### Amdahl's law: the ceiling on any speedup
If a fraction `p` of the time is sped up by factor `s`, total speedup = 1 / ((1 - p) + p / s).
- Speeding up a part that is 10% of runtime by 100x gives at most ~1.11x overall.
- Work on the biggest slice first. Also the reason more threads stop helping once serial parts dominate.

### Percentiles, not averages
- Report p50, p95, p99 and worst, never only the mean. Users feel the slow frame or slow click.
- Dan Luu's talk: one service had server-side p99 around 16 ms but client-side p99 around 240 ms; measure where the user stands, not only inside the server.
- Averaging per-shard percentiles hides bad nodes; a 10x worse tail on 1 of 100 nodes moved the average only about 9%.
- Coordinated omission: a closed-loop benchmark that waits for each reply stops sending during a stall, so it never records the delayed requests. Use a fixed-rate load generator, or record intended send time.
- Coarse metrics hide bursts (an example p99 of 0.37 ms vs a real ~580 ms with minute-resolution data).

### Big-O in practice
- Big-O decides at scale; constants decide at small n. A linear scan of 50 items in a contiguous array beats a hash lookup. Measure at your real n.
- Easy real wins: accidental O(n^2) (search inside a loop, string concatenation in a loop, repeated `list.Contains`), N+1 queries, redoing work per frame that could be done once.
- Choose the structure by the dominant operation: lookup by key (dictionary/set), ordered iteration (array/list), FIFO (queue), "have I seen this" (hash set). 

### Data locality
Memory is hundreds of times slower than cache (see the latency table). Contiguous arrays of plain data beat pointer-chasing graphs of small objects. 
- Games: arrays of structs, batched draws, object pooling to avoid allocation spikes and GC hitches.
- C#: avoid per-frame allocations in hot paths (`Span<T>`, reuse buffers); GC pauses show up as hitches.
- UI lists: virtualize (WPF `VirtualizingStackPanel`), render only visible rows.

### Batch and reduce round trips
Latency is paid per call. One bulk request/query/write beats N small ones; coalesce rapid updates (debounce saves, one `Dispatcher` update per tick, one network message per frame).

### Caching, carefully
A cache is a second copy of state, which breaks the single-source-of-truth rule ([[eng-state-and-data-modeling]]). Before adding one:
1. Is the work really the bottleneck (measured)?
2. What invalidates it? Name every write path that changes the source. "There are only two hard things: cache invalidation and naming things" is attributed to Phil Karlton.
3. Bound its size and give entries a lifetime.
4. Decide what happens on miss under load: only one caller should recompute (avoid a stampede).
5. Can the app work if the cache is empty? (SRE separates latency caches, which are optional, from capacity caches, which become a hard dependency.)
Alternatives that need no invalidation: compute once at startup/load, immutable precomputed data, memoize a pure function.

### Startup and I/O
Defer what the first screen does not need; show the window first; load lazily ([[desktop-startup-speed]]).

## Gotchas
- Measuring in Debug, with a debugger attached, or on a tiny dataset.
- Optimizing what is easy to measure instead of what is large.
- Micro-benchmarks that the compiler optimizes away (use the result).
- Logging inside hot loops costs more than the code around it.
- A cache with no invalidation story is a stale-data bug waiting; a stale save or setting is worse than a slow one.
- Pre-optimizing readability away: a 5% win that makes code unreadable fails the simplicity priority ([[eng-simplicity-and-coupling]]).

## Related
- [[eng-latency-numbers-and-budgets]] — the targets and base numbers
- [[perf-first-desktop]] — keep the UI thread free
- [[eng-concurrency-mental-models]] — when parallelism actually helps
- [[eng-state-and-data-modeling]] — caches as duplicate state
- [[desktop-startup-speed]] — startup specifics
- [[performance]] — Roblox-specific performance
- [[math-statistics-for-small-data]] — percentiles and confidence for timings
- [[responsiveness-and-latency]] — the user-facing budgets results are judged against
- [[unity-performance]] — the Unity profiler workflow
- [[godot-3d-performance]] — the Godot profiler workflow

## Sources
- https://danluu.com/latency-pitfalls/ (percentiles, coordinated omission; checked 2026-12-03)
- https://martinfowler.com/bliki/TwoHardThings.html (Karlton attribution; checked 2026-12-03)
- https://sre.google/sre-book/addressing-cascading-failures/ (latency vs capacity caches; checked 2026-12-03)
- Amdahl formula: standard result, not fetched. Rob Pike's rules of programming were not retrievable (HTTP 403) so are not cited.
