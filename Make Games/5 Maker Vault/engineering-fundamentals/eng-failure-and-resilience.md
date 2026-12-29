---
description: 'Designing for things going wrong: fail fast vs degrade gracefully, timeouts on everything, retries with capped backoff and jitter, retry budgets, load shedding, crash-only recovery, the power-dies-now test. Read before any network call, file write, bot, updater or long-running job.'
tags: [engineering-fundamentals]
updated: 2026-12-03
---
# Failure and resilience

Assume every call can be slow, fail, or happen twice, and the machine can die between any two lines.

## How-to / examples
### Fail fast vs degrade gracefully
- Fail fast on programmer errors and corrupt invariants: assert, throw, log with context. Continuing on bad state corrupts more state.
- Degrade gracefully on environmental failures (network down, API quota, missing optional file): keep the core working, show the user a plain message, retry later.
- Degraded modes are rarely exercised; Google SRE says test them regularly. Add a switch that forces the degraded path so you can see it.

### Timeouts on everything
No timeout means a stuck call holds a thread, a socket and a user forever.
```csharp
using var http = new HttpClient { Timeout = TimeSpan.FromSeconds(10) };
using var cts = new CancellationTokenSource(TimeSpan.FromSeconds(5));
await http.GetAsync(url, cts.Token);
```
```js
const r = await fetch(url, { signal: AbortSignal.timeout(5000) });   // Node 18+/browsers
```
```python
requests.get(url, timeout=(3, 10))      # (connect, read); default is NO timeout
```
- Set both connect and request timeouts. AWS: pick an acceptable false-timeout rate (example 0.1%) and use the downstream latency percentile for it (p99.9 in the example).
- A timeout that includes connection setup can fail after restarts; AWS fixed a 20 ms one by opening connections at startup.
- Propagate one absolute deadline down a call chain and drop work that cannot finish in time (SRE).

### Retries: capped exponential backoff with jitter
- Retry only transient errors (timeouts, 429, 503, connection reset). Never retry bad input or auth failures.
- Retries are "selfish": they spend server capacity for your success. Under overload they make it worse.
- Backoff spreads retries over time; jitter stops clients retrying in lockstep. The widely used "full jitter" form (AWS Architecture Blog):
```python
sleep = random.uniform(0, min(cap, base * 2 ** attempt))   # e.g. base 0.5 s, cap 30 s
```
- Limit attempts (3 is a common default, a convention) and total time. Retry at one layer only: AWS shows 3 retries across 5 layers multiplies load 243x (3^5); SRE shows 3 layers of 3 retries giving 64 attempts.
- Prefer a retry budget (a token bucket or "N retries per minute") to per-call counts.
- Honor `Retry-After` and Discord/Roblox rate-limit headers when the server tells you ([[discord-rate-limits-and-reliability]]).
- Retrying a request with side effects needs an idempotency key ([[eng-concurrency-mental-models]]).

### Load shedding and queues
- A bounded queue plus "drop or reject when full" beats an unbounded one that grows until memory dies. Bots: drop stale events rather than processing a backlog in order.
- Do the cheap version of the work when overloaded (SRE: search a cached subset, cheaper ranking). Games: lower tick rate or effects first, never input handling.

### Crash-only mindset and recovery
- Design so that a kill at any moment is safe: startup always runs the same recovery path, instead of having a separate "clean shutdown" path that is the only well-tested one.
- Write state as: temp file, flush to disk, atomic replace, keep a backup ([[safe-persistence]]).
- Journal long jobs (video or data pipelines): write each finished step's output under its final name only when complete, and have the job skip steps whose output exists. Rerun equals resume.
- Never delete the old data until the new data is verified readable.

### The "power dies right now" test
Walk through your save or install flow line by line and ask what is on disk if power dies after each line.
1. After the temp file is half written: old file intact? (must be yes)
2. After flush, before replace: old file intact, temp ignored on load?
3. After replace: new file complete?
4. Mid-migration: can the previous version still open its own file?
Dan Luu's survey (Pillai et al. findings) shows most tested software, including git, LevelDB and Zookeeper, failed this kind of test; the common mistakes were assuming syscalls are ordered or atomic, and "rename" is atomic only during normal operation, not necessarily across a crash. For durability fsync the file, and on Linux the parent directory; macOS needs `F_FULLFSYNC`. On Windows use `FlushFileBuffers` / `Flush(true)` ([[safe-persistence]]).

### Circuit breakers and health
AWS notes circuit breakers add modal behavior that is hard to test and can lengthen recovery; for a solo project prefer simple timeouts, bounded retries and a visible "offline" state ([[scenarios-and-states]]).

### The "bad Wi-Fi" test list (TikTok lesson, 2026-12-03)
Test every app that talks to a server against these before calling it done:
- Wi-Fi cuts out right after paying (did the charge go through? does the app know?).
- The same request hits twice (double tap, retry): needs an idempotency key so nothing is charged or created twice.
- Switching from Wi-Fi to mobile data mid-request.
- Slow 3G-speed data.
- Hotel or school Wi-Fi that blocks your API.
- The API takes 30 seconds to answer (timeout, spinner, cancel).
- The AI provider is down.
- The server returns an error but the app shows nothing (every error needs a visible message).
- An image never loads (placeholder, no broken layout).
- Login expires mid-session (send to login, keep their work).
- A push notification opens something that was deleted.
Tools: browser DevTools network throttling and offline mode; the Windows/phone airplane-mode toggle; Roblox Studio's Network Simulator ([[rbx-testing-and-tooling]]). How each state should look, plus the real-life interruptions list (calls, app killed, phone dies mid-save): [[scenarios-and-states]].

## Gotchas
- Retries without jitter after an outage can re-crash the service the moment it recovers.
- Cold caches and cold starts are slow; restarting everything at once is a load spike. Ramp up.
- Swallowing exceptions to "keep running" hides the first error; log the first failure with context, then degrade.
- A health check that only checks "process alive" says nothing about being useful.
- Failure paths are the least-tested code; force them (kill the network, fill the disk, kill -9 mid-save) at least once per feature.

## Related
- [[safe-persistence]] — the concrete atomic-write code
- [[eng-concurrency-mental-models]] — idempotency and ownership
- [[eng-testing-for-solo-devs]] — how to force failure paths in tests
- [[crash-reports-and-local-logs]] — logging what you need after a crash
- [[desktop-auto-updates]] — updater must survive a kill mid-update
- [[discord-rate-limits-and-reliability]] — backoff and restarts in a real bot

## Sources
- https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter (AWS Builders' Library, formerly aws.amazon.com/builders-library; checked 2026-12-03)
- https://sre.google/sre-book/addressing-cascading-failures/ (checked 2026-12-03)
- https://danluu.com/file-consistency/ (checked 2026-12-03)
- Full-jitter formula and the "3 attempts" default come from memory of the AWS Architecture Blog post "Exponential Backoff and Jitter"; that page's body would not load here, so treat the formula as unverified this session.
- TikTok by ryannaghib, "Your vibe coded app on BAD Wi-Fi", auto-captions read 2026-12-03.
