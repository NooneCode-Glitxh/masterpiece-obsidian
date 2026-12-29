---
description: 'Tycoon and management sims (Game Dev Tycoon, Two Point-style): the systems-optimization fantasy, loop, Steam hit rates for management and city builders, and a small solo scope. Read before designing a business, theme-park or shop game. Thinly sourced.'
tags: [game-genres]
updated: 2026-12-03
---
# Tycoon and management sim

Tags: **[src]** read, **[snip]** search snippet only, **[rule]** my judgment. Thinnest sourced of the set: Two Point and design-lesson searches returned nothing. Treat design levers as hypotheses.

## How-to / examples

**Fantasy.** You are the boss of a small thing that becomes a thriving machine; you read the numbers, fix bottlenecks, and watch the money rise.

**Loop**
- Second: place, hire, set price, watch customers.
- Minute: read a problem (queues, losses), fix it, see the numbers change.
- Session: expand to a new tier, unlock a new building or ruleset.
- Long run: a flourishing empire, achievements.

**Fun levers** [rule]
- Legible cause and effect: every number the player manipulates has a visible, near-term effect.
- Bottleneck puzzles: the satisfaction of finding the one cause behind many symptoms.
- Layered economy with a few knobs (price, staff, quality) rather than dozens.
- Cute or funny character in the simulation (customers, staff) so watching is a reward.
- Shared with [[genre-idle-incremental]]: growth feels good; shared with [[genre-rpg-progression]]: unlocks pace the mid-game.

**Pacing / math.** Tiered unlock gating every 20-30 minutes [rule]. Economy should be tuned so a typical player has about 1-2 meaningful decisions per minute without being idle or overloaded [rule]. For costs and balance review use [[math-probability-and-expected-value]] (random events) and the balance-review skill.

**Onboarding.** A guided first build: place one thing, see a customer, make a first profit within 3 minutes. Hide advanced stats until they matter [rule]. Save at predictable points.

**Hits vs flops (evidence)**
- Steam 2025 tag counts: management 19 of 549 reached 1,000 reviews (3.4%); city builder 2 of 397 (0.5%) [src: Zukowski; tag mapping approximate; tycoon was not its own row]. City builders are a graveyard unless the game has a fresh angle.
- Game Dev Tycoon (Greenheart Games, 2013, DRM-free, $7.99): the studio put a cracked copy on the Pirate Bay in which players eventually lose money to piracy; in day one reportedly 94% (3,104) of players ran the cracked version and 6% (214) the paid one [snip: press coverage]. Lesson that holds: low-cost indie tycoons spread by story, not just by game; piracy was also publicity.
- Hit pattern: a theme with built-in humor or recognition (game dev, hospitals, theme parks) plus legible systems [rule].

**Audience / discovery.** Steam management fans, YouTube/Twitch "I built an empire" content, mobile players [rule]. Quantic Foundry: Strategy and Completion motivations [rule].

**Monetization.** Premium on Steam; mobile uses timers and gems, which damage the genre's trust [rule]. Do not invent figures.

**Solo-dev scope.** Medium. Simulation and UI density cost more than art. Start with one room, 5 items, 1-2 customer types. UI clarity is the real work ([[game-ui-by-genre]] strategy row).

**Minimum fun prototype.** One shop, 3 products, a price slider, customers that arrive by demand curve, daily profit report. Pass: a tester changes a price, sees the effect and runs the next day voluntarily.

**Notable examples (own words).** Game Dev Tycoon: you run a game studio and choose genres and platforms. Two Point Hospital: comedic hospital management (not researched here). RollerCoaster Tycoon and Prison Architect are other known ones (not researched) [rule].

## Gotchas
- Spreadsheets with a skin: if the player can solve it with one formula, there is no game.
- Overlapping systems no one can read; add tooltips that explain a number's causes.
- Late-game stalls when money has nothing to buy.

## Related
- [[genre-idle-incremental]] — number growth and prestige math
- [[game-ui-by-genre]] — strategy / management UI
- [[scoping-and-mvp-triage]] — keep systems few
- [[pricing-and-value-for-makers]] — pricing your own premium game
- [[rbx-genre-tycoon]] — the Roblox dropper tycoon and its stealing and rebirth layers
- [[thinking-systems-and-feedback-loops]] — stocks, flows and loops the sim is built on
- [[gl-economy-design]] — income curves, faucets and sinks

## Sources
- Zukowski 2025: https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/ (checked 2026-12-03)
- Game Dev Tycoon piracy (snippets): https://www.pcgamer.com/indie-development-sim-game-dev-tycoon-gives-pirates-a-taste-of-their-own-torrenting/ , https://money.cnn.com/2013/04/29/technology/innovation/game-dev-tycoon-piracy/index.html
