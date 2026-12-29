---
description: 'Perceived-performance numbers: response-time limits, input-to-feedback budgets, animation durations, frame budgets, startup targets, audio-plugin thread rules, how to measure. Read before building anything where speed is the feature.'
tags: [ui-ux]
updated: 2026-12-03
---
# Responsiveness and latency

Instant input feedback is the top priority for most tools. This note is the numbers. Pair with [[motion-and-timing]] (durations/easing), [[scenarios-and-states]] (loading rows), [[software-by-type]] (per-app feel).

## Recommendations
- Suggested defaults: press feedback in the same frame as the input (<=16 ms visual change), any result in <=100 ms, anything slower shows a state immediately, never a frozen UI.
- Work that can exceed 100 ms never runs on the UI thread (WPF dispatcher, Electron renderer, Godot main thread, JUCE message thread). Move it to a worker and post the result back.
- Prefer showing last-known data instantly (cached state) then refreshing, over a blank loading state.
- Restore window and last view from persisted state before any network or disk scan completes.
- Animate only `transform`/`opacity` (web) or GPU-composited properties; never animate layout on a hot path.

## The response-time limits (NN/g, Miller 1968 / Card 1991)
| Delay | What it means | What to do |
|---|---|---|
| ~0.1 s | Feels instantaneous; no feedback needed beyond showing the result | Target for clicks, toggles, menu open, typing echo |
| ~1.0 s | Limit for flow of thought to stay uninterrupted; user loses the sense of directly operating on data | 0.1-1 s needs no special indicator. Past 1 s, show that work is happening (cursor change, inline state) |
| ~10 s | Limit for keeping attention on the dialogue | Percent-done progress with an estimate and a way to cancel |
- Doherty threshold (Laws of UX): feedback within 400 ms keeps users engaged. It is the outer bound for "system answered", not a target; 100 ms is the target.
- NN/g progress rules: under ~1 s show nothing (a looped animation distracts); 1-10 s spinner or skeleton (NN/g reserves looped spinners for ~2-10 s); 10 s+ percent-done; use percent-done under 10 s when counting a known set ("Updating 3 of 50"). Static "Loading..." text alone is discouraged (cannot tell if stuck). Start the bar slower and speed up near the end so it does not stall at 99% (not in the NN/g article; unverified).

## Input-to-feedback budgets (rules of thumb unless sourced above)
| Interaction | Budget | Notes |
|---|---|---|
| Button press visual state | <= 1 frame (16 ms) | Show pressed state on mouse-down, not mouse-up, for tool UI |
| Hover highlight | <= 50 ms, 0-100 ms transition | Instant in dense lists; fade only on large surfaces |
| Keystroke echo in a text field | <= 50 ms | Anything slower is felt as lag |
| Search-as-you-type results | first results <= 100 ms; debounce network 150-250 ms | Local index: no debounce, filter per keystroke |
| Command palette open (hotkey to visible, focused) | <= 100 ms | Keep the window pre-created and hidden, show on hotkey |
| Drag | cursor-to-element lag <= 1 frame | Follow the pointer directly; smoothing/lerp on a dragged item reads as lag |
| Scroll | 60 fps minimum; no layout work per scroll event | Virtualize lists over ~200 rows |
| Window open / panel switch | <= 200 ms to usable | Render the shell first, fill data after |
| Audio knob drag | UI redraw each frame; parameter sent immediately | See audio thread rules below |
- Wait starts at the input, not after the app notices it (NN/g): give acknowledgment on the click itself. Disable or swap the control on first click so double-submits are impossible; never use a "don't click twice" warning.

## Optimistic UI
- Use when: the action succeeds >99% of the time and is reversible (toggle, rename, reorder, like, add to list, local settings).
- Apply the change instantly, run the real work in the background, roll back with a visible, plain message on failure ("Couldn't save, put back").
- Do not use for: payments, deletes with no undo, anything where failure is common, anything another system must confirm (account changes, publishing).
- Local-first beats optimistic: write to local state/disk first, sync later; the UI never waits on the network.

## Animation durations: instant vs sluggish (rules of thumb; see [[motion-and-timing]])
| Purpose | Duration |
|---|---|
| Hover/press color change | 0-100 ms |
| Small element enter/exit (tooltip, toggle, checkbox) | 100-150 ms |
| Menu/popup/flyout open | 120-200 ms; close faster than open (~60-70%) |
| Panel/dialog/page transition | 200-300 ms |
| Large or full-screen move | 300-400 ms max |
- Over ~400 ms on a frequent action feels sluggish; users repeat it hundreds of times. Frequent actions (palette open, tab switch, hotkey panels) get no entrance animation or <=100 ms.
- Ease-out (decelerate) for things entering, ease-in for leaving. Never animate on the critical path of input: the state change is instant, the animation only dresses it.
- Respect reduced motion (OS setting): swap movement for a fade or nothing.

## Frame budget
| Refresh | Per frame | Practical UI budget |
|---|---|---|
| 60 Hz | 16.7 ms | ~10 ms of your own work, rest is the compositor/OS |
| 120 Hz | 8.3 ms | ~5 ms |
| 144 Hz | 6.9 ms | ~4 ms |
- A missed frame is a visible hitch; consistent 16.7 beats an average of 10 with spikes. Measure p95/p99 frame time, not the mean.
- Game UI: HUD updates must not allocate per frame; cache text/layout and update only on value change.

## Startup targets (desktop; rules of thumb, tune per app)
| App kind | Cold to usable window | Warm / hotkey summon |
|---|---|---|
| Launcher / palette / tray utility | <= 500 ms | <= 100 ms (resident process) |
| Productivity/editor | <= 1-2 s to window, content streams in | <= 500 ms |
| Heavy tool (DAW, IDE, 3D) | splash acceptable, <= 5-10 s | n/a |
| Audio plugin editor open | <= 200-300 ms (rule of thumb) | cache assets |
- Show the real window frame within ~200 ms with last-session layout; load content after. A splash screen is a last resort and still needs to be instant itself.
- WPF: ReadyToRun/ NGEN to cut JIT, avoid heavy work in `App.OnStartup`, defer plugin/module discovery. Electron: lazy-require modules, avoid sync IPC, create the window early and `show` on `ready-to-show`, snapshot or cache. Tauri: small bundle, show window after first paint.
- Persist and restore state exactly (priority #2): window rect, view, scroll, selection.

## Audio plugin UI thread rules (JUCE)
- The audio thread (`processBlock`) never allocates, locks a mutex, does file/network I/O, logs, or touches Component/UI. Budget is the buffer time (e.g. 64 samples at 48 kHz = 1.33 ms) shared with every other plugin.
- Move data audio -> UI with lock-free structures: atomics for single values (meter peak, gain reduction), SPSC FIFO (`juce::AbstractFifo`) for waveform/FFT blocks. UI polls with a `Timer` (30-60 Hz is enough for meters); never call UI from the audio thread.
- Move data UI -> audio via `AudioProcessorValueTreeState` parameters or atomics, never by calling processor methods that lock.
- Editor drawing: `setBufferedToImage(true)` for static layers (backgrounds, scales), repaint only dirty regions (`repaint(bounds)`), pre-render knob filmstrips or cached paths, avoid per-frame path/gradient creation. OpenGL context only if profiling shows software rendering is the bottleneck; it adds host-compat risk.
- Parameter changes from the UI must apply immediately and be smoothed in DSP (`SmoothedValue`), not in the UI, to avoid zipper noise while keeping the control feeling instant.
- Opening/closing the editor must not stall audio and must not leak (the processor outlives the editor).

## How to measure
| What | Tool |
|---|---|
| Frame time, jank, CPU/GPU on Windows | PresentMon, Windows Performance Recorder + Analyzer (WPA), PIX for GPU work |
| WPF | Visual Studio Performance Profiler, `dotnet-trace` |
| Web/Electron/Tauri webview | Chrome DevTools Performance panel, Long Tasks, `performance.mark/measure`, INP (target <= 200 ms, web.dev "good") |
| Input latency end-to-end | 240 fps phone camera slow-mo, count frames from click to change (4 frames at 240 fps = 16.7 ms) |
| Startup | timestamp at process start vs first paint vs interactive, logged; run cold (after reboot) and warm |
| Audio plugin | pluginval at high strictness; host CPU meter; log processBlock max time vs buffer time; use `juce::ScopedNoDenormals` in processBlock |
| Godot | built-in Profiler/Monitors, frame time graph |
- Log first-paint and ready-to-interact timestamps in every app and keep them in the build output so regressions show.
- A change that makes a measured path slower than its row above is a bug, not a trade-off.

## Gotchas
- A spinner shown for a <1 s wait reads as flicker (NN/g); delay showing it ~300-1000 ms, then keep it visible >= ~500 ms once shown (rule of thumb; the delay numbers are not NN/g's).
- Skeletons and shimmer do not replace speed; they make waits feel shorter only (NN/g skeleton article).
- Debounce is a latency tax; for local filtering do not debounce.
- Average FPS hides hitches; GC pauses, sync disk reads, and font/asset loads on first use are the usual spikes. Pre-warm.
- Windows timer resolution defaults to ~15.6 ms; `DispatcherTimer` and `Timer`-based animation stutter. Use render-frame callbacks (`CompositionTarget.Rendering`, `requestAnimationFrame`).
- Fake progress (bar that animates but is not tied to work) erodes trust; use indeterminate when unknown.
- Hidden/background windows (tray apps, Electron `backgroundThrottling`) get throttled timers; the summon path can feel slow for that reason.

## Related
- [[perf-first-desktop]] — keep the UI thread free to hit these budgets
- [[game-feel]] — input buffering and hit-stop timing
- [[performance]] — frame budgets on Roblox
- [[pcwin-input-and-display-latency]] — what a Windows PC adds to input and display lag
- [[pcwin-audio-latency-for-daw]] — buffer sizes and audio latency budgets in FL Studio
- [[desktop-startup-speed]] — measuring and cutting cold start for desktop apps
- [[eng-latency-numbers-and-budgets]] — turning a target into a per-stage latency budget
- [[time-perception-and-sync-thresholds]] — the human timing thresholds behind these limits
- [[math-statistics-for-small-data]] — p95/p99 instead of averages when measuring latency

## Sources
- https://www.nngroup.com/articles/response-times-3-important-limits/
- https://www.nngroup.com/articles/progress-indicators/
- https://www.nngroup.com/articles/skeleton-screens/
- https://lawsofux.com/doherty-threshold/
