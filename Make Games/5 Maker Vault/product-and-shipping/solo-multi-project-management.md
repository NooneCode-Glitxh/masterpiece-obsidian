---
description: 'Running many projects as one person: one-page roadmap, personal kanban with WIP limits, estimating in ranges, context-switching cost, themed work blocks, weekly review, parking lot. Read when juggling several projects, deciding what to work on, planning a week, or when a project stalls.'
tags: [product-and-shipping]
updated: 2026-12-03
---
# Solo multi-project management

Solo makers often juggle apps, games, mods, plugins, music, sites and bots on limited, interrupted time. The enemy is not lack of ideas; it is too many things open and every switch being expensive.

## How-to
1. **Cap work in progress.** Personal kanban (Jim Benson): visualize work and limit WIP. Suggested default (rule of thumb): 1 active project, 1-2 "warm" (ship-ready tasks only), everything else Parked. Lower WIP means things finish sooner (queueing math: average time in system = WIP / throughput, Little's law).
2. **Board columns:** Parked / Next / Doing (limit 1-3 cards) / Waiting (blocked on something) / Done. Cards are outcomes you can verify ("installer builds and runs on a clean user"), not "work on UI".
3. **One-page roadmap per project** (already the CLAUDE.md phased roadmap): Now / Next / Later, plus the done list ([[finishing-solo-projects]]). Review lines, do not grow into a Gantt chart. Dated decisions go in MEMORY.md.
4. **Estimate in ranges, with the track record.** Own-task estimates run optimistic (planning fallacy; Buehler et al. 1994). Give best case / likely / worst case, and pad the likely from your history: compare past estimate vs actual per project type and keep that ratio in a notes file. Use the outside view: "similar mods took 2-3 weekends" beats bottom-up guesses. State confidence, not a single date.
5. **Respect switching cost.** Gloria Mark (UC Irvine): interrupted work was resumed on average after 23 min 15 s, often after about two other tasks, and people interrupt themselves often; that is an average for same-day resumption, not a universal recovery time. Practical: batch by theme (a code day, an art day, a music night) instead of rotating every hour; end each session with a "next action" line in MEMORY.md so a cold start takes minutes. Leaving every project so you can pick it up cold is exactly this.
6. **Time-aware planning.** Plan in sessions, not days: "a 90-minute session" is a unit. A task that does not fit one session gets split until the first piece does.
7. **Weekly review (15-20 min, same slot each week):**
   - What shipped or moved? Update the boards and MEMORY.md.
   - Anything stalled > 2 weeks? Cut scope, re-plan, park or kill ([[finishing-solo-projects]]).
   - Pick next week's 1-3 outcomes; check they fit actual available time.
   - Empty the parking lot into Later or delete.
   - Look at deadlines tied to real dates (pitches, releases, birthdays).
8. **Parking lot for new ideas.** One file, one line each, date. Starting a new project requires an existing one to ship or be parked. "Hell yeah or no" (Derek Sivers) as the entry filter.
9. **Pick what to work on**: (a) anything with a date or a waiting person, (b) the project closest to shipping (finish before start), (c) the one with the biggest unlocked value per hour, (d) otherwise the one you are most energized for, since energy is a real resource.
10. **Delegate in parallel** where hands are free: dispatch agents for independent units while you do the thing only you can do (listening, eyeballing).

## Examples
- Week with 6 sessions: 3 on the closest-to-ship project, 1 on a pitch with a deadline, 1 admin/review, 1 fun session on a parked idea. The fun session is planned, so it does not hijack the rest.
- A stalled game: review shows 3 weeks uphill on netcode. Options: shrink to local multiplayer, park, or time-box a spike of one session.
- Switch day: finish with "next: wire save slot 2; failing test in X" in MEMORY.md before closing.

## Gotchas
- A board with 40 cards is a graveyard; prune weekly.
- Planning replaces doing when it takes more than about 10% of the time (rule of thumb).
- Do not maintain a tool for this; plain markdown beats a Jira clone.
- WIP limits fail if "warm" projects get real work; keep them to maintenance and release tasks.
- The 23-minute figure is widely misquoted as a general law; do not cite it as one.
- Estimates become promises when shared; share ranges and dates with caveats.

## Related
- [[finishing-solo-projects]] — what "done" means and when to kill
- [[scoping-and-mvp-triage]] — keeping each project small
- [[claude-code-practices]] — session habits that make cold starts cheap
- [[thinking-laws-of-work]] — the laws behind the WIP and estimate rules
- [[deep-work-and-flow-for-solo-dev]] — protecting deep-work blocks

## Sources
- Gloria Mark interview, Gallup Business Journal ("Too Many Interruptions at Work"): https://news.gallup.com/businessjournal/23146/too-many-interruptions-work.aspx (via search, 2026-12-03)
- Buehler, Griffin, Ross 1994 (planning fallacy): https://en.wikipedia.org/wiki/Planning_fallacy (checked 2026-12-03)
- Jim Benson, Personal Kanban (book, 2011), WIP limits; Little's law (standard queueing result): not fetched, unverified here.
- Derek Sivers, Hell Yeah or No: https://sive.rs/hy1 (via search, 2026-12-03)
