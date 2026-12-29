---
description: 'Why solo projects die and how to actually finish: appetite/time-boxes, vertical slice first, written "done" definition, scope hammering, the last-10% trap, ship-small-and-often. Read when starting, stalling on, or deciding whether to cut/kill any project (app, game, mod, plugin, site, bot).'
tags: [product-and-shipping]
updated: 2026-12-03
---
# Finishing solo projects

Finishing is a skill, not a mood (Derek Yu's "Finishing a Game": it is learnable like art or code). The failure mode is almost never "ran out of ideas"; it is a project with no end condition that slowly grows until a newer, shinier project beats it.

## How-to
1. **Set an appetite before a design.** Shape Up (Basecamp): an estimate starts with a design and ends with a number; an *appetite* starts with a number and ends with a design. Decide "this is worth 2 weeks of evenings" first, then shape the biggest version that fits. Fixed time, variable scope.
2. **Write the "done" list on day 1, 5-8 lines.** Each line testable in under a minute ("installs, opens in under 1 s, remembers window size, uninstall leaves nothing"). Anything not on the list is v2. Pair with a plain definition of done: you can run it right now.
3. **Vertical slice before breadth.** One path end to end, real quality, fake the rest: a Godot game = title to one playable room to win/lose to quit; a JUCE plugin = loads in FL, one knob, audio passes, state saves/restores; a Fabric mod = one item that works in survival, has a texture, survives world reload; a Discord bot = one command, deployed, restarts clean. See [[scoping-and-mvp-triage]] for choosing the slice by riskiest assumption.
4. **Scope hammering.** Shape Up term: forcefully question every feature to cut scope to fit the time box. Ask of each item: what breaks if it ships without it? Who is it for? Is there a 20% version?
5. **Hill chart per scope** (Shape Up): a piece of work is *uphill* while it still has unknowns, *downhill* once only execution remains. Do the uphill (unknown) parts first. If something has sat uphill for a week, it is the real risk; cut it or change the approach.
6. **Circuit breaker.** Shape Up's default: a project that does not ship in its cycle is cancelled, not auto-extended. Extension must be a deliberate new decision with a smaller scope. Use this for hobby builds: at the deadline, ship what exists, shelve it, or kill it. Never silently continue.
7. **Ship small, ship often.** A release every 1-2 weeks (even a rough itch.io/GitHub build, a mod version bump, a site preview) forces integration, packaging and install problems to surface early. Packaging last is how "done" projects stay unshipped. See [[plugin-testing-formats-and-shipping]], [[release-checklist]].
8. **Finish the boring parts on purpose**: settings persistence, uninstall, error states, icon, name, page, screenshots. These are the "last 10%" and decide whether anyone else can use it.

## The last 10% trap
- Cargill's "ninety-ninety rule" (Bell Labs, popularized by Jon Bentley 1985): the first 90% of the code takes 90% of the time; the remaining 10% takes the other 90%. Treat it as a reminder to budget for polish, packaging and edge cases, not as a measured law.
- Planning fallacy: in Buehler, Griffin & Ross (1994), psychology students predicted ~33.9 days for a thesis and took ~55.5 days; only about 30% finished in their predicted time (numbers as reported by secondary sources). Outside observers guess more accurately than you do about your own tasks. So: multiply your gut estimate and use ranges ([[solo-multi-project-management]]).

## Why solo projects die (checklist to diagnose a stalled one)
- No "done" list, so no finish line.
- Core risk never tested (the fun/the DSP/the netcode), polish done on top of an unproven idea.
- Scope grew by features nobody asked for, usually "while I'm here".
- Tool or engine churn (rewrite in a new framework instead of shipping).
- Shiny-object switch: a new idea feels better than a stuck old one because it is all uphill-fun and no downhill grind. Rule: a new idea goes in the parking lot file, and gets started only when something ships.
- Nobody is waiting. Give it one real user or a public date (devlog post, mod page, "ships Friday").

## Examples
- Casino-style card game: pick one game table as the slice, finish it with save, sound and menu, then add the next table; do not build five half tables.
- A mod: ship the 1-item version to a friend's modpack first; add item 2 only after item 1 survives a reload and a crash test.
- A site: preview link live by the end of day 1 with real content, then iterate; do not perfect the hero before the page exists.

## Gotchas
- A time box without a smaller scope is just a missed deadline. Cut scope, not quality of what remains (if responsiveness and stability are your quality bar, cut breadth first).
- "Almost done" with no list is how projects sit for months. Re-read the done list; if it is all checked, ship.
- Do not use "ship small" to ship broken. Small and solid, not small and unstable.
- Killing a project is a valid finish if recorded: one line in its MEMORY.md on why and what was learned.

## Related
- [[scoping-and-mvp-triage]] — choosing what the slice and the cuts are
- [[solo-multi-project-management]] — limiting how many projects are open at once
- [[iteration-and-feedback-loops]] — what to do after the first small ship
- [[platform-comparison]] — picking where the finished thing ships
- [[thinking-cognitive-biases-for-builders]] — biases that kill or drag out projects
- [[song-feedback-and-iteration]] — finishing a song

## Sources
- Basecamp, Shape Up ch. 3 (appetite, fixed time/variable scope, six-week cycle, circuit breaker) and glossary (hill chart, scope hammering): https://basecamp.com/shapeup (checked 2026-12-03)
- Derek Yu, "Finishing a Game" (2010) and the Spelunky book (Boss Fight Books, 2016), via secondary summaries; primary post not read in full: https://www.derekyu.com (not fetched)
- Ninety-ninety rule, Cargill/Bentley: https://en.wikipedia.org/wiki/Ninety%E2%80%93ninety_rule (checked 2026-12-03; exact wording unverified against the 1985 column)
- Buehler, Griffin, Ross 1994, J. Personality and Social Psychology 67(3) 366-381: https://en.wikipedia.org/wiki/Planning_fallacy (figures via secondary source)
