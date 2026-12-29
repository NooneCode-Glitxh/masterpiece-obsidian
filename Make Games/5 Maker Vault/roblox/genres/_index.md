---
description: 'Index of the Roblox genre library: 12 genre notes (loop, fun, onboarding, monetization, live-ops, scope, minimum prototype, mass-production), a volume-picking ranking, a dated top-chart snapshot and the source-quality legend. Pick notes by their one-line description.'
tags: [roblox, genre, index]
updated: 2026-12-03
---
# Roblox genres

Each note covers: core loop, fantasy, what makes it fun, session length and first 5 minutes, social hooks, progression, monetization norms, update cadence, example games in my own words, solo scope, a minimum fun version, a **Mass-production** section (kit reuse, quality floor, fast-build estimate, trend risk), gotchas and sources.

**Source tags used in every note:** **[src]** page read; **[snip]** search snippet or secondary summary only; **[vendor]** fan/stat/marketing site, treat as approximate; **[rule]** my judgment or estimate. Player counts are third-party snapshots, never revenue.

| Note | What's in it |
|---|---|
| [[rbx-genre-picking-for-volume]] | Ranking of all genres by speed x earning x kit reuse, how Voldex / Do Big / BIG Games / Splitting Point pick and grow games, trend-scouting steps, kill rules, mechanics-vs-assets line. Start here when choosing what to build. |
| [[rbx-genre-obby]] | Obby/parkour: Tower of Hell and ball-obby, fair-jump and respawn rules, fastest genre to ship, small ceiling. |
| [[rbx-genre-tycoon]] | Dropper tycoon plus the steal/rebirth twist; kit reuse is very high; first payoff in 30 s. |
| [[rbx-genre-simulator-collect]] | Simulator and pet collection: zones, egg odds rules, Pet Simulator 99 weekly cadence, safest big ceiling. |
| [[rbx-genre-tower-defense]] | Classic TD vs anime gacha TD, unit-content cost, the ASTDX migration warning. |
| [[rbx-genre-horror-coop]] | Doors / Dandy's World style runs: scare craft from a DevForum guide, collection retention, pre-run shop. |
| [[rbx-genre-horror-asymmetric]] | Killer vs survivors and infection rounds (Piggy, Forsaken): balance, lobby fill, spectating; fits infection-style games. |
| [[rbx-genre-battlegrounds-pvp]] | Anime battlegrounds and ranked shooters (Rivals, Strongest Battlegrounds): movesets, ELO, netcode cost; hardest to ship. |
| [[rbx-genre-roleplay-life-sim]] | Brookhaven, Adopt Me, Dress to Impress: social sandbox vs round-based dress-up, trade safety, contextual offers. |
| [[rbx-genre-farm-steal-trade]] | Grow a Garden / Steal a Brainrot wave: timers, stock rotation, 500 CCU to 22M story (self-reported), fast fade, ethics. |
| [[rbx-genre-survival-coop]] | 99 Nights in the Forest: day/night loop, 3-month build, weekly "Update Party", client-predicted interactions. |
| [[rbx-genre-fishing-rng-idle]] | Fisch, Fish It, Sol's RNG: luck stats, mutations, Roblox's expected-value economy example, clone in two weeks. |
| [[rbx-genre-party-social]] | Party, minigames, hangouts: round skeleton and intermission offers; evidence thin, flagged. |

## Reading order
1. [[rbx-genre-picking-for-volume]] to choose.
2. The genre note for the choice.
3. Platform-wide notes: [[monetization-and-retention]], [[ui-and-feel]], [[data-and-saving]], [[performance]], [[networking-and-security]].

## Snapshot: top experiences, 2026-12-03 (third-party)
Source: endgametools.com, "players on computer, worldwide, per Roblox's charts", 15:10 UTC; cross-checked loosely against statroblox.com (December 2026, no timestamp), which showed the same order with slightly different counts **[vendor]**. Numbers move hourly; use for relative size only.

| # | Game | Players | Genre note |
|---|---|---|---|
| 1 | Steal An Egg and Collect Rare Pets | 734,015 | farm-steal-trade (loop not read) |
| 2 | Adopt Me! | 555,386 | roleplay-life-sim |
| 3 | Blox Fruits | 338,567 | battlegrounds-pvp style anime action (not read) |
| 4 | Brookhaven RP | 314,644 | roleplay-life-sim |
| 5 | 99 Nights in the Forest | 172,641 | survival-coop |
| 6 | RIVALS | 132,846 | battlegrounds-pvp |
| 7 | Murder Mystery 2 | 132,631 | party-social / horror-asymmetric |
| 8 | Pet Simulator 99 | 129,097 | simulator-collect |
| 9 | Snipe For Animals | 121,546 | collect/steal wave (not read) |
| 10 | Anime Crusaders X | 111,086 | tower-defense (not read) |
| 14-16 | Fisch / Fish It / One Block Horrors But Gun | 77K / 77K / 77K | fishing-rng-idle |
| 18 | Sol's RNG x Ado | 58,874 | fishing-rng-idle |
| 19 | Dandy's World | 58,251 | horror-coop |
| 21 | Steal a Brainrot | 57,234 | farm-steal-trade |
| 25 | Toilet Tower Defense | 45,424 | tower-defense |

Reading it: two collect/steal titles lead, pet/RPG evergreens (Adopt Me, Brookhaven, Blox Fruits) hold the middle, horror and co-op survival hold 170K and 58K, and Grow a Garden is absent from the top 40.

## What I found about public vaults and knowledge bases
- I found no public Obsidian vault, digital garden or wiki written by Roblox developers about genres or game design (searches 2026-12-03 on Obsidian/GitHub/DevForum terms). Hits were generic game-design vaults (e.g. a Codeberg guide to using Obsidian for game design) and "awesome-roblox" GitHub lists about code and open-source tools, not design.
- The closest to a genre knowledge base: Roblox's own Creator Hub game-design section (Design for Roblox, Core loops, Onboarding, Quest design, Season pass, Contextual purchases, Balance virtual economies, LiveOps) and its machine-readable index https://create.roblox.com/docs/llms.txt **[src: referenced by the Creator Hub page I read]**; DevForum Creator Spotlights and Community Tutorials; Rowatcher and similar sites publish genre articles but are **[vendor]** quality.
- Structure I borrowed: Roblox's three-part core loop (minute interaction, most-repeated mechanic, progression engine) **[src]**, and its content-cadence vs major-update split **[src]**.

## Gotchas
- Chart data is third-party and moves; re-check before quoting.
- Several named games were not read (marked in text); do not treat their loops as verified.
- Rowatcher figures are often undated; treat as approximate.
- Release cadences, revenue and ownership details come from news summaries and can conflict.

## Related
- [[monetization-and-retention]] — receipts, paid-random rules, onboarding
- [[ui-and-feel]] — mobile-first UI
- [[game-ui-by-genre]] — HUD per genre including Roblox
- [[player-motivation-sdt-and-play-styles]] — why genres hook
- [[roblox-resources]] — authoritative docs

## Sources
- Creator Hub game design hub: https://create.roblox.com/docs/production/game-design (read 2026-12-03)
- Design for Roblox: https://create.roblox.com/docs/production/game-design/designing-for-roblox (read)
- Recommended strategies: https://create.roblox.com/docs/get-started/strategies (read)
- Chart snapshot: https://endgametools.com/en/roblox/charts (read, 2026-12-03 15:10 UTC)
- Chart cross-check: https://statroblox.com/leaderboards/playing (read, December 2026)
- Per-note source lists are at the bottom of each genre note
