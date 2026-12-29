---
description: 'Mental models for doing more than one thing at once: threads vs async vs message passing, what a race really is, the one-owner rule, per-stack thread rules (WPF, JUCE, Godot, Roblox, Node, Fabric), idempotency. Read before touching threads, async, callbacks, events or shared data.'
tags: [engineering-fundamentals]
updated: 2026-12-03
---
# Concurrency mental models

Concurrency bugs are timing bugs: they pass 99 runs and fail on the hundredth. Reduce the ways timing can matter instead of trying to test it away.

## How-to / examples
### The three models
| Model | Idea | Fits |
|---|---|---|
| Threads + shared memory | Many workers touch the same data, locks guard it | CPU parallel work; hardest to get right |
| Async / event loop | One thread, work is chopped at `await`; nothing runs "at the same time" | I/O-bound apps: JS, Godot, Luau, WPF UI code |
| Message passing / owner | Data has one owner; others send it requests | UI thread, audio thread, game server, bots |
Prefer the lowest row that solves the problem. The simplicity principle says: single owner + messages first, locks last.

### The one-owner rule
Each mutable thing belongs to one thread/context. Others ask, they never reach in.
- WPF: UI objects belong to the UI thread; background work returns plain data and the UI thread applies it ([[perf-first-desktop]]).
- Fabric mods: game state belongs to the server thread (or client render thread). Network handlers run elsewhere, so hop over before touching the world:
```java
// Fabric networking receiver: hand off to the owning thread
context.server().execute(() -> doWorldChange(player));      // server side
MinecraftClient.getInstance().execute(() -> updateScreen()); // client side
```
- Godot: scene tree is main-thread only; a worker thread uses `call_deferred` to hand results over.
```gdscript
func _worker():
    var data = parse_big_file()
    call_deferred("_apply", data)       # runs on the main thread
```
- Roblox/Luau: scripts are cooperative (no preemption), but anything that yields (DataStore, `WaitForChild`, `task.wait`, remote calls) lets other code run. See race below.
- Node/browser JS: one thread, event loop. CPU-heavy work blocks everything; move it to a Worker / worker_threads.
- JUCE: the audio thread owns real-time state; the UI talks to it through atomics or lock-free queues, and the audio thread never blocks ([[juce-audio-thread-realtime-rules]]).

### What a race really is
A race is a check-then-act (or read-modify-write) where the world can change between the two steps. It exists wherever a gap exists, including single-threaded code with a yield:
```lua
-- Luau: still a race, because GetAsync yields
local coins = store:GetAsync(key)       -- other code runs here
store:SetAsync(key, coins + 10)         -- may overwrite a concurrent change
-- fix: do the read-modify-write atomically
store:UpdateAsync(key, function(old) return (old or 0) + 10 end)
```
```csharp
if (!File.Exists(p)) File.WriteAllText(p, x);   // C#: TOCTOU; use FileMode.CreateNew and catch IOException
```
Fixes, in order of preference: remove the shared mutable state; give it one owner; make the operation atomic (`UpdateAsync`, `Interlocked`, DB transaction); only then a lock.

### Locks, if you must
- Hold for the shortest span, never across I/O, `await`, or a callback into unknown code.
- Fixed global lock order prevents deadlock.
- C# async: `lock` cannot contain `await`; use `SemaphoreSlim` or, better, a `Channel<T>` consumed by one reader.
```csharp
var ch = Channel.CreateUnbounded<SaveRequest>();
_ = Task.Run(async () => { await foreach (var r in ch.Reader.ReadAllAsync()) Save(r); }); // one writer, no locks
```
Same shape serializes file saves ([[safe-persistence]]).

### Async specifics
- Async is about not waiting, not about parallel speed. `await` on the UI thread resumes on the UI thread (WPF) so UI code after it is safe.
- Fire-and-forget loses exceptions; always observe the task or log in a catch.
- Cancellation is part of the design: pass a token/abort signal, so closing a window or leaving a screen stops the work.
- Python pipelines: threads help I/O only (the GIL serializes Python bytecode); use processes for CPU work (`concurrent.futures`).

### Idempotency: make repeats harmless
Messages arrive twice (retries, double clicks, reconnects). Design handlers so doing it twice equals once.
- Use a request id / token and remember it, or set an absolute value (`hp = 50`) instead of a delta (`hp -= 10`).
- Discord interactions: a handler may be redelivered after a timeout; ack fast, dedupe by interaction id ([[discord-rate-limits-and-reliability]]).
- Multiplayer: server applies inputs by sequence number ([[small-multiplayer-netcode]]).
- Retrying is only safe on idempotent calls ([[eng-failure-and-resilience]]).

## Gotchas
- "It works on my machine" with one core or a debugger attached hides races; debugger pauses change timing (heisenbugs, [[eng-debugging-fundamentals]]).
- UI-thread freezes are usually a sync wait on async work (`.Result`, `.Wait()` on the UI thread deadlocks in WPF).
- Cached `Dispatcher`/context captured wrong: a continuation on a pool thread touching UI throws.
- Callbacks fired from a thread you did not choose (native library, network lib): assume a foreign thread, hop to the owner first.
- Logging from the audio thread allocates and locks: not allowed.

## Related
- [[perf-first-desktop]] — concrete WPF/Tauri/Electron thread rules
- [[juce-audio-thread-realtime-rules]] — the strictest thread contract
- [[eng-state-and-data-modeling]] — less shared mutable state, fewer races
- [[eng-failure-and-resilience]] — retries need idempotency
- [[networking-payloads]] — Fabric packet handling

## Sources
- https://jepsen.io/consistency (consistency models as sets of allowed histories; checked 2026-12-03)
- https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ (idempotency and retries; checked 2026-12-03)
- Per-stack thread rules: summarized from existing vault notes and the engines' documented behavior; the Fabric `execute` and Godot `call_deferred` snippets were not re-verified against current API docs this session.
