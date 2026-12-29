---
description: 'Concrete problem-solving moves: Polya''s four steps and heuristics, rubber-ducking, divide and conquer, working backwards, constraints as tools, "make it work, make it right, make it fast", bisecting, minimal repro. Read when stuck, when a task feels too big, or before starting an unfamiliar build.'
tags: [thinking-and-decisions]
updated: 2026-12-03
---
# Problem-solving moves

Use when you do not know what to do next. Pick one move, spend 10-15 minutes, then reassess.

## How-to / examples

### Polya's method (How to Solve It, 1945)
Four steps:
1. Understand the problem: what is the unknown, the data, the condition? Restate it in your own words. Draw it.
2. Devise a plan: Polya's heuristic questions include: have you seen a similar problem; can you solve a smaller or special case; can you work backwards from the goal; can you split it; can you add an auxiliary element or subproblem; can you generalize; can you assume the opposite and find a contradiction.
3. Carry out the plan, checking each step.
4. Look back: does the answer make sense, can you verify it another way, what worked and where else could it be used.
- Example (mod): "make the boss drop a unique item." Unknown: the drop. Data: loot table format and version. Similar problem: how vanilla gives an item to a mob. Plan: copy that pattern, one drop, test, then add the unique logic. Look back: write what worked in your project notes.
- Step 1 is the one people skip. Half of stuck is solving the wrong problem.

### Rubber ducking
- Explain the problem aloud or in writing, line by line, to a duck or to Claude, as if the listener knows nothing. The act of explaining exposes the gap.
- Example (plugin): saying "the gain is applied here, then the meter reads after" reveals the meter reads before. Works because it forces step-by-step order, not because the duck helps.

### Divide and conquer
- Split a big problem into independent smaller ones; solve and test each.
- Example (app): launcher won't start -> window shows? settings load? update check? Test each alone. Example (game): "multiplayer is broken" -> connects? moves sync? state restores? See [[small-multiplayer-netcode]].
- For bugs, bisect: halve the search space (comment out half, revert to a midpoint commit, disable half the mods) and repeat. Finds a cause in log2(n) steps. This is what `git bisect` does.

### Minimal reproduction
- Strip everything until the bug still happens with the least possible. The cause often shows once the noise is gone, and you have a test for the fix. See [[crash-reports-and-local-logs]].

### Working backwards
- Start from the finished result and ask what must be true just before it, repeating. Good for plans with a hard end state.
- Example (release): done = a user can download, install and launch. Before that: signed or documented build; before that: clean-machine test; before that: a build script. This ordering exposes missing pieces early. See [[release-checklist]].
- Example (pitch): the goal is a reply; what makes someone reply? A first line about their problem; what do you need for that? Their site reviewed.

### Constraints as tools
- A tight limit forces decisions and makes finishing possible: three colors, one font, one screen, 60 seconds of gameplay, one instrument, a 2-hour time box. Unlimited options stall work.
- Example (game jam style): one mechanic, one room. Example (mix): only EQ and level, no new plugins; if it works then, additions are choices not fixes.
- Use the opposite when stuck on a creative problem: add an arbitrary constraint to unblock.

### Make it work, make it right, make it fast
- Common software maxim, credited to Kent Beck (his 2016 post words it "make it run, make it right, make it fast"; origin of the exact phrase not pinned down, some attribute it to the Unix tradition). Sequence and focus, one at a time:
  1. Work: get the behavior correct end to end, however ugly.
  2. Right: clean structure, names, edge cases, tests.
  3. Fast: only after measuring, optimize the parts that matter.
- Caution: where speed is the feature (audio thread, startup, input), design the budget in from step 1 and measure early; do not wait for step 3 to find out the architecture cannot meet it. See [[perf-first-desktop]], [[juce-audio-thread-realtime-rules]].
- Related to Gall's law: a working simple version first ([[thinking-laws-of-work]]).

### Other quick moves
- Change one thing at a time; keep a log of tries and results.
- Check what is actually running (stale build, wrong file) before theorizing.
- Take a break or switch tasks 15 minutes; the answer often arrives (anecdotal; not studied here).
- Ask a better question: "what changed since it last worked?" beats "why is it broken?"

## Gotchas
- Heuristics are prompts, not recipes. Polya's own list is a set of questions, not an algorithm.
- Rubber ducking only works if you say it in order and in plain words; skipping steps defeats it.
- Divide and conquer fails when the parts interact (a timing bug between two systems). Test the seam, not just the pieces.
- Constraints can be arbitrary pain. Drop the constraint if it blocks the main goal.
- "Make it fast" as the last step is wrong for latency-critical designs.
- Working backwards needs a clear end state; for exploration, go forward in small experiments.

## Related
- [[thinking-core-mental-models]] — first principles, inversion
- [[thinking-laws-of-work]] — Gall, Pareto
- [[thinking-decision-making-tools]] — when the problem is a choice, not a puzzle
- [[crash-reports-and-local-logs]] — evidence gathering for debugging
- [[claude-code-practices]] — handing problems to agents with a brief
- [[eng-debugging-fundamentals]] — the code-specific debugging method

## Sources
- Polya, How to Solve It (1945); heuristic list via https://en.wikipedia.org/wiki/How_to_Solve_It (checked 2026-12-03)
- Make it work / right / fast: Beck attribution via search results (checked 2026-12-03); phrase origin unverified. Beck 2016 post reproduced at https://gist.github.com/furey/52722325dfe3473ab0f8b653c157d374 (seen in search result only).
- Rubber duck debugging: from The Pragmatic Programmer (Hunt and Thomas, 1999); not re-fetched.
