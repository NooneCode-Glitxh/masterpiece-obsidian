---
description: 'The raw latency numbers every project shares (cache, memory, SSD, network), how to turn a target (60 fps, 5 ms audio buffer, 100 ms click) into a time budget, and where time really goes. Read before deciding what is "fast enough" or what to optimize.'
tags: [engineering-fundamentals]
updated: 2026-12-03
---
# Latency numbers and budgets

Speed is a budget you spend, not a vibe. Pick the target in milliseconds, subtract what is fixed, and only the remainder is yours.

## How-to / examples
### Orders of magnitude (the famous table)
Jeff Dean / Peter Norvig list, "~2012" per the gist that circulates it. Absolute values have moved (SSDs and networks are faster now); the ratios are what to remember. Measure your own machine before trusting any row.

| Operation | ~2012 |
|---|---|
| L1 cache reference | 0.5 ns |
| Branch mispredict | 5 ns |
| L2 cache reference | 7 ns |
| Mutex lock/unlock | 25 ns |
| Main memory reference | 100 ns |
| Send 1 KB over 1 Gbps | 10 us |
| Read 4 KB random from SSD | 150 us |
| Read 1 MB sequentially from memory | 250 us |
| Round trip inside a datacenter | 500 us |
| Read 1 MB sequentially from SSD | 1 ms |
| Disk seek | 10 ms |
| Packet CA to Netherlands and back | 150 ms |

Takeaways that hold on any stack:
- Memory is ~200x slower than L1; disk seek is ~100,000x slower than memory; an internet round trip is ~1,000,000x slower than a cache hit. Each step down the table needs a different strategy (batch, cache, prefetch, go async).
- The cheapest I/O is the one you skip. One read of a 1 MB file beats 1,000 reads of 1 KB.
- These figures ignore queuing and contention. Under load, real latency is worse and has a long tail (see [[eng-measure-first-performance]]).

### Human thresholds (Nielsen, 1993, still the reference)
- 0.1 s: feels instantaneous. 1 s: flow of thought stays unbroken. 10 s: attention limit.
- The rule "input feedback must feel instant" means the visible reaction (press state, caret, cursor) lands well inside 0.1 s, ideally within a frame or two. The detailed UI numbers live in [[responsiveness-and-latency]].

### Frame budgets (pure arithmetic: 1000 ms / fps)
| Target | Per frame |
|---|---|
| 30 fps | 33.3 ms |
| 60 fps | 16.7 ms |
| 120 fps | 8.3 ms |
| 144 fps | 6.9 ms |

The budget covers input, game logic, physics, render submission and GPU together. If the whole frame is 16.7 ms, a 5 ms hitch is 30% of it. Judge by worst frames (p99), not the average fps.

### Audio buffer budgets (arithmetic: samples / sample rate)
| Buffer | 44.1 kHz | 48 kHz |
|---|---|---|
| 64 | 1.45 ms | 1.33 ms |
| 128 | 2.90 ms | 2.67 ms |
| 256 | 5.80 ms | 5.33 ms |
| 512 | 11.6 ms | 10.7 ms |

Your plugin's `processBlock` must finish well inside one buffer period on a loaded machine, or the host drops out. Use under half as a working rule (a convention, not a spec). Rules for what is allowed in that thread: [[juce-audio-thread-realtime-rules]]; system-side latency: [[pcwin-audio-latency-for-daw]].

### Turning a target into a budget
1. State the target and the percentile ("click to visible response under 100 ms at p95").
2. List fixed costs you cannot change (OS input, vsync, display, network RTT).
3. Remainder / number of stages = per-stage budget. Anything over budget gets a named owner.
4. Measure with a stopwatch at the real boundaries, not in your head.
```csharp
var sw = Stopwatch.StartNew();           // C#: Stopwatch is high-resolution
DoWork();
Debug.WriteLine($"{sw.Elapsed.TotalMilliseconds:F2} ms");
```
```gdscript
var t := Time.get_ticks_usec()           # GDScript
do_work()
print((Time.get_ticks_usec() - t) / 1000.0, " ms")
```
```js
const t = performance.now(); doWork(); console.log(performance.now() - t); // JS (web, Node)
```
```lua
local t = os.clock(); doWork(); print((os.clock() - t) * 1000) -- Luau (Roblox)
```

### Where time actually goes (common surprises)
- Startup: loading and JIT/parse work, not your algorithm ([[desktop-startup-speed]]).
- "Slow UI" is usually one blocking call on the UI thread ([[perf-first-desktop]]).
- A feature that does N network or disk round trips in a loop pays N x latency; batching to 1 trip is a bigger win than any micro-optimization.
- Cold start vs warm: first call pays cache misses, JIT, connection setup. Measure both.

## Gotchas
- Quoting the average hides the tail; users feel the bad frame, not the mean.
- Debug builds and "run in IDE" numbers are not release numbers.
- Do not copy the 2012 column into a document as current fact; label it as order-of-magnitude.
- A timer around async code measures scheduling, not work, unless you await the work.

## Related
- [[eng-measure-first-performance]] — what to do once a budget is blown
- [[responsiveness-and-latency]] — UI-specific response and animation numbers
- [[juce-audio-thread-realtime-rules]] — what the audio-thread budget forbids
- [[eng-concurrency-mental-models]] — which thread the budget is charged to

## Sources
- https://gist.github.com/jboner/2841832 (latency table, "~2012", attributed to Dean/Norvig; checked 2026-12-03)
- https://www.nngroup.com/articles/response-times-3-important-limits/ (Nielsen, 1993; checked 2026-12-03)
- Frame and audio tables are arithmetic, not sourced figures.
