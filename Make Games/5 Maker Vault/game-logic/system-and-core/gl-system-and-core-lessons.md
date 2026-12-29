---
description: 'Lessons from real builds about startup and the core loop: slow starts from the wrong shader compiler, silent exits when one graphics backend is missing, runs that die without a report, slow hidden timers, docs that ran ahead of code, frame budgets. Read before setting up an app or game core, its startup path or its graphics backend.'
tags: [lessons, game-logic, system-and-core, startup, performance, rendering]
updated: 2026-12-03
---
# System and core lessons

Startup and core-loop bugs from real builds.

## Check every time
- **Startup must not depend on the working folder.** Symptom: the game loads very slowly. Cause: Bevy looks for `dxcompiler.dll` only in the working folder, so starting from a shortcut or another folder fell back to the old FXC compiler; dozens of shaders kept the screen black up to the cap and models stayed out for many seconds. A prop file check also waited behind shader builds. Fix: ship DXC beside the exe (pinned by SHA), give shader builds half the threads, move the prop check to disk threads, and write the compiler in use to a graphics log. Check: verify starts the exe from a different working folder and fails if the log does not name DXC or the first frame with models is over budget.
- **Graphics backends fall back in order and say so when all fail.** Symptom: on a PC without DX12 the app exited silently. Cause: Windows tried DX12 only. Fix: DX12, then Vulkan, then GL, then a message box (no box when headless). Check: a test that forces each backend off in turn and asserts the next is tried.
- **Every run leaves a report, even when it panics, closes or loses the device.** Runs that died left nothing to read. Fix: the report is written at start saying FAIL and rewritten to PASS only at the end; the exit code is 1 unless the run finished. Check: verify treats a missing or FAIL report as a failure, never a pass.
- **Hidden or minimized windows keep real time.** Timers ran several times too slow when the window was hidden because they were tied to frame ticks. Fix: split work on a wall clock from per-frame drawing. Check: a test that advances wall time with no frames and asserts timers fired.
- **Nothing blocking runs on the frame thread.** File reads and saves were moved off the frame thread to a saver thread. Check: frame-time tests use the wall clock, best of 3 (CPU-clock tests hide blocking, see [[rust-bevy-lessons]]).
- **Navigation screens appear on the press frame.** Map, directory and controls screens must never wait on a load (see [[gl-input-lessons]]).
- **Real mode and demo data are separate from the first commit.** Made-up data leaked into real runs several times (see [[ui-ux-lessons]] and [[gl-save-and-load-lessons]]). Default: a `--real` path and a demo tag on every made-up value.
- **Audit the design docs against the code and drive one full run end to end before trusting the loop.** Symptom: a payout described in the core-loop doc was not in code; the first boss win skipped a floor, the last boss looped forever, and one function had no callers. Cause: docs got ahead of the build. Fix: the payout built, the floor route rebuilt. Check: a payout probe, a run-route probe, a full-run probe and real-render flow shots of a whole run. A port hit the same class from the other side: docs and code disagreed on a payout rate (see [[unity-lessons]]).
- **Gameplay beat timers and feel tweens pause with the game; whoever changes time scale restores the value it found.** Symptom: a knockout beat ran out behind the pause menu and the reward or death screen came up behind it. Fix: pausable timers (`create_timer(t, false, false, true)`), `TWEEN_PAUSE_STOP`, one owner for `Engine.time_scale`. Check: a feel probe; reverting the pausable timer fails it.
- **Async work stops when its owner leaves.** Godot awaits resumed after a table left the tree, and a Unity card game kept playing after a mid-round close (see [[godot-lessons]], [[unity-lessons]]). Check: teardown probes that close every table mid-action.
- **Death and every other run end go through one function.** Going broke at settle time, 0 health and a sacrifice all end the session through the single death branch, so no path leaves a locked room. Check: a death probe drives each way to die.
- **Nothing per frame reads a value that does work.** A property that ran a seeded spin on every read failed the zero-allocation test (see [[unity-lessons]]).
- **Build and run the shipped executable early.** The exported build had its own bugs: screenshots packed into a very large exe, a segfault on relative log paths, a dev menu reachable in release (see [[godot-lessons]]). Check: probes run inside the exported exe.

## Recommendations
- Startup: no "press any button" text; any button skips; no boot screen.
- Speed first: very high fps on a good PC, fast start. A slow start is a bug, not polish.
- Skip a separate demo build; ship one build that runs real, with made-up data only for headless tests.
- Every room or feature works for real; placeholder rooms are a bug list, not a finish line.
- Build a mechanic exactly as described; do not invent structure around it.
- For a new system, offer a numbered list of ideas first and build only what gets picked.
- A change to one table, mode or level applies to all of them unless said otherwise.
- Run loop: start at home; running out of money means death and the next character starts with a small stake; no going home between floors.

## Related
- [[gl-system-and-core-design]] — core loop and state design
- [[gl-system-and-core-by-engine]] — engine setup recipes
- [[desktop-startup-speed]] — startup speed rules for desktop apps
- [[eng-measure-first-performance]] — measure before tuning
- [[eng-failure-and-resilience]] — fail loud, leave a trace
- [[rust-bevy-lessons]] — Bevy traps behind several of these
- [[godot-lessons]] — Godot traps behind the game items
- [[gl-activities-lessons]] — rounds and tables that run on this loop
