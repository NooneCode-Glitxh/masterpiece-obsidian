---
description: 'Named rules of thumb about work, each with the exact claim, source and an example from maker projects: Pareto, Goodhart, Parkinson, Hofstadter, Gall, Conway, Brooks, Lindy, Sturgeon, Murphy. Read when estimating, scoping, picking a metric or deciding what to rewrite.'
tags: [thinking-and-decisions]
updated: 2026-12-03
---
# Laws of work

These are observations, not physics. Use each as a prompt to check your plan, then verify with real data.

## How-to / examples

### Pareto (80/20)
- Claim: a few causes produce most effects. Pareto noted in 1906 that about 80% of Italian land was held by about 20% of owners; Juran later applied it to quality ("the vital few and the useful many"). The numbers are a pattern, not always exactly 80/20.
- Use: before polishing, find the vital few. Crash logs: fix the top reported crash first. Pitch: the first screen and logo decide most of the impression. Mix: vocal level and low-end clean-up beat plugin choice.
- Example (app): profile startup; one or two calls usually dominate. See [[desktop-startup-speed]].

### Goodhart's law
- Claim: Goodhart 1975: a statistical regularity tends to collapse once pressure is put on it for control purposes. Popular form (via Strathern): when a measure becomes a target, it stops being a good measure. Campbell's law is a close relative.
- Use: before choosing a number to chase, ask how it could be gamed, including by you.
- Example: chasing "downloads" -> clickbait title; chasing "lines of code" or "hours at desk" -> bloat; targeting "average ms" hides awful p99 spikes. Track a few metrics plus the real experience (play it, hear it).
- Related: the cobra effect, where an incentive rewards worsening the problem.

### Parkinson's law
- Claim: work expands to fill the time available (C. Northcote Parkinson, The Economist, 1955, satire later a 1957 book).
- Use: set a deadline shorter than comfortable for tasks with a clear end. A "first pass in 2 hours" box beats an open evening.
- Example: a landing page draft; a mix rough; a mod feature. Time-box, then judge what exists.

### Hofstadter's law
- Claim: "It always takes longer than you expect, even when you take into account Hofstadter's law." (Gödel, Escher, Bach, 1979.)
- Use: when you estimate, assume overrun and add buffer; compare against past real durations. See planning fallacy in [[thinking-cognitive-biases-for-builders]].
- Example: you say the port takes a weekend; the last two ports took three weekends. Quote a client the longer figure, deliver sooner.

### Gall's law
- Claim: "A complex system that works is invariably found to have evolved from a simple system that worked" and a complex system designed from scratch never works (John Gall, Systemantics). The book adds that a simple system may or may not work.
- Use: start from the smallest version that works end to end, then grow it.
- Example (game): one room, one enemy, win and lose screens first, before the 20-weapon system. (Same idea as a prototype slice.) Example (multiplayer): two clients moving squares synced before lobbies. See [[small-multiplayer-netcode]].

### Conway's law
- Claim: organizations produce designs that copy their communication structure (Melvin Conway, "How Do Committees Invent?", Datamation, April 1968).
- Use: for a solo dev it shows up as module boundaries matching how you think and work. If one "Utils" file is where everything lives, the design mirrors one person's head. When bringing in helpers or agents, split the code along the seams you want them to own.

### Brooks's law
- Claim: "Adding manpower to a late software project makes it later" (Fred Brooks, The Mythical Man-Month, 1975). Brooks called it an outrageous oversimplification; the cause is onboarding and communication overhead rising with team size.
- Use: adding people (or parallel agents) to a tangled task adds coordination cost. Parallelize only independent units.

### Lindy effect
- Claim: for non-perishable things (books, ideas, technologies), expected remaining life grows with age; it does not apply to living things. Mandelbrot gave the math (1982); Taleb popularized it (Antifragile, 2012).
- Use: when picking tech for something that must last, prefer what has survived (SQLite, plain HTML, JUCE) over this year's framework. For a throwaway prototype, newness is fine.
- Example: a client site that must run for 5 years -> static HTML over a trendy builder.

### Sturgeon's law
- Claim: 90% of everything is crud (Theodore Sturgeon, 1950s; in print in Venture Science Fiction, Sept 1957).
- Use: reassures you when most of your ideas, takes or drafts are bad; the point is to produce enough and filter. Also: when judging a field by its average output you will think it all bad; judge its best.
- Example: record many vocal takes and comp; generate several art options and keep one.

### Murphy's law
- Claim: if something can go wrong, it will; the folk version of designing for failure. The origin story is disputed; not verified here.
- Use: ask "what if this runs 1000 times with bad input?" Defaults, validation, backups. See [[safe-persistence]].

## Gotchas
- Laws are quoted to win arguments. Check them against your own data (your estimate history, your crash logs).
- Pareto: the vital few change after you fix them; re-measure.
- Goodhart: refusing all metrics is also a mistake. Use metrics as indicators, not targets.
- Parkinson with an unrealistic deadline just produces rushed work; set tight but possible.
- Gall's law does not forbid planning; it says do not deliver a big untested design in one step.
- Lindy says nothing about quality, only survival odds.

## Related
- [[thinking-cognitive-biases-for-builders]] — planning fallacy behind Hofstadter
- [[thinking-systems-and-feedback-loops]] — why Goodhart and Brooks happen
- [[thinking-problem-solving-moves]] — "make it work first" is Gall in practice
- [[code-style]] — keeping code simple as it evolves
- [[solo-multi-project-management]] — where Parkinson, Hofstadter and WIP limits bite
- [[game-metrics-that-matter]] — Goodhart's law when one metric becomes the goal

## Sources
- Pareto principle: https://en.wikipedia.org/wiki/Pareto_principle (checked 2026-12-03)
- Goodhart's law: https://en.wikipedia.org/wiki/Goodhart%27s_law (checked 2026-12-03)
- Parkinson's law: https://en.wikipedia.org/wiki/Parkinson%27s_law (checked 2026-12-03; first-sentence wording unconfirmed)
- Hofstadter's law: https://en.wikipedia.org/wiki/Hofstadter%27s_law (checked 2026-12-03)
- Gall's law: https://en.wikipedia.org/wiki/John_Gall_(author) (checked 2026-12-03)
- Conway's law: https://en.wikipedia.org/wiki/Conway%27s_law (checked 2026-12-03; article says 1967 intro, 1968 publication)
- Brooks's law: https://en.wikipedia.org/wiki/Brooks%27s_law (checked 2026-12-03)
- Lindy effect: https://en.wikipedia.org/wiki/Lindy_effect (checked 2026-12-03)
- Sturgeon's law: https://en.wikipedia.org/wiki/Sturgeon%27s_law (checked 2026-12-03)
- Murphy's law origin: not verified.
