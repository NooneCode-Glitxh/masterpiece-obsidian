---
description: 'Systems thinking for builders: stocks and flows, reinforcing and balancing loops, delays, and Donella Meadows'' leverage points, applied to game economies, habits, mod ecosystems and a freelance pipeline. Read when a number keeps drifting, a fix backfires, or you are designing an economy or incentive.'
tags: [thinking-and-decisions]
updated: 2026-12-03
---
# Systems and feedback loops

A system is parts plus the links between them plus a purpose. Most "mystery" behavior (inflation, burnout, a pile-up of bugs, a viral hit) is a loop.

## How-to / examples

### Stocks and flows
- Stock: an amount that accumulates (coins held, bug backlog, subscribers, savings, battery). Flow: the rate it changes (coins earned per minute, bugs fixed per week).
- A stock only changes through its flows. To change a stock you must change an inflow or an outflow; nothing else works.
- Game example: player gold is a stock. Faucets (quest rewards, drops) are inflows; sinks (shop, repair, upgrades) are outflows. If faucets exceed sinks, gold piles up and prices feel meaningless. Check it with a spreadsheet of gold per hour in vs out. See [[gl-economy-design]] for game economies and [[monetization-and-retention]].
- Work example: your "to-do backlog" stock grows if tasks arrive faster than you finish them. Two fixes only: slower inflow (say no, quote scope tight) or faster outflow (cut scope, batch).

### Reinforcing loops (snowball)
- More leads to more. Compounds up or down.
- Examples: more downloads -> higher on the mod listing -> more downloads. Good reviews -> more clients -> more reviews. Also bad: a crash makes players leave, fewer players means fewer bug reports, bugs stay. In a game, win-more mechanics let the leader run away.
- Reach for it when: you want growth (feed the loop early) or runaway (cap the gain).

### Balancing loops (thermostat)
- A gap from a goal triggers action that closes the gap. Stabilizes.
- Examples: autosave and restore; difficulty that eases after repeated deaths; rubber-banding in racing; a rate limiter; a budget that stops spending. See [[discord-rate-limits-and-reliability]].
- Weak or missing balancing loops are why things drift. Add one when a value should stay in a band (CPU load, gold, response time).

### Delays
- Effects arrive late, so people over-correct: turn the shower knob, nothing happens, turn more, then scalding.
- Examples: a price change shows in sales a week later; a release's crash reports arrive days after; mix changes sounded different after a break. Wait one full cycle before the next adjustment, and change one thing at a time.

### Meadows' leverage points
Donella Meadows ranked 12 places to intervene in a system, weakest first (her paper "Leverage Points: Places to Intervene in a System"):
12 constants and numbers; 11 buffer sizes; 10 stock-and-flow structure; 9 delay lengths; 8 strength of balancing loops; 7 gain of reinforcing loops; 6 information flows (who sees what); 5 rules (incentives, constraints); 4 power to change the structure itself; 3 goals; 2 the mindset behind the system; 1 power to transcend paradigms.
- Practical reading: tweaking numbers (12) is the most common move and the weakest. Look up the list before tuning: add feedback (6) or change the rule (5) first.
- Game: instead of changing a drop rate from 5% to 6% (12), show the player a visible pity counter (6, information) or change the rule so duplicates convert to currency (5).
- App: instead of speeding every screen up a bit, show instant pressed state and progress (information flow) so slowness is bearable.
- Business: instead of lowering price, change the rule: flat package, deposit up front.
- Mod: instead of fixing the same config bug per report, make the config validate and self-heal (a balancing loop).

## Gotchas
- Fixing the symptom with the weak lever (a number) and calling it solved; it drifts back.
- Policy resistance: if you push on a loop and nothing changes, another loop is pushing back. Find it instead of pushing harder.
- Reinforcing loops look great early and then hit a limit. Ask what the limiting loop is (inventory, your time, server cost).
- Meadows' ranking is her judgment, not a measured law. Higher points are harder and riskier to change. The page itself says so; use it as a prompt, not a rule.
- Drawing the loop is the work. Sketch boxes (stocks) and arrows (flows) with + and - signs before changing anything.

## Related
- [[thinking-core-mental-models]] — second-order effects is loop-thinking in short form
- [[thinking-laws-of-work]] — Goodhart's law is a feedback loop gone wrong
- [[thinking-decision-making-tools]] — pick moves once the loop is mapped
- [[game-feel]] — feedback loops at the moment-to-moment scale
- [[monetization-and-retention]] — economy and retention loops in Roblox
- [[genre-tycoon-management]] — tycoon games as stocks-and-flows sims
- [[gl-economy-design]] — faucets and sinks as stocks and flows

## Sources
- Meadows, "Leverage Points: Places to Intervene in a System" (Sustainability Institute, 1999; list verified): https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/ (checked 2026-12-03)
- Meadows, Thinking in Systems (2008): stocks, flows, loops, delays; not re-fetched.
