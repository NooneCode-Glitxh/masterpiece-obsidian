---
description: 'How to rank Roblox genres for shipping many games: speed to ship x earning potential x kit reuse, how portfolio studios (Voldex, Do Big, BIG Games, Splitting Point) pick and grow games, trend-scouting steps, kill rules, and where borrowing mechanics ends and copying assets begins. Read before choosing the next game to build.'
tags: [roblox, genre]
updated: 2026-12-03
---
# Picking genres for volume

Tags: **[src]** page read; **[snip]** search snippet / secondary only; **[vendor]** fan/stat/marketing site; **[rule]** my judgment. Direction: Roblox tolerates some low-effort games, but not crazy amounts; keep each game good while mass-producing. This note turns that into a pick rule. Scores below are my estimates, not measured data.

## How-to / examples

**Ranking (speed x earning potential x kit reuse; each 1-5, product shown).**
Earning potential is judged from how large the top examples are on the 2026-12-03 chart snapshots (CCU), not from revenue; no revenue figures were found for any game **[vendor charts]**.

| Rank | Genre note | Speed | Earn | Reuse | Score | Half-life of a trend | Note |
|---|---|---|---|---|---|---|---|
| 1= | [[rbx-genre-simulator-collect]] | 4 | 5 | 5 | 100 | Years (PS99, Bee Swarm still charting) | Safest big ceiling; needs content volume |
| 1= | [[rbx-genre-farm-steal-trade]] | 4 | 5 | 5 | 100 | Weeks to months | Highest ceiling, shortest life; trading needs dupe-proof code |
| 3= | [[rbx-genre-fishing-rng-idle]] | 4 | 3 | 5 | 60 | Months | Clones appear in two weeks |
| 3= | [[rbx-genre-tycoon]] | 4 | 3 | 5 | 60 | Years as a base, weeks as a twist | Twist (steal, defend) is the hook |
| 5 | [[rbx-genre-obby]] | 5 | 2 | 5 | 50 | Years | Fastest to ship, small ceiling |
| 6 | [[rbx-genre-horror-coop]] | 3 | 4 | 4 | 48 | Months (mascot trend) | Polish is the cost |
| 7 | [[rbx-genre-horror-asymmetric]] | 3 | 3 | 4 | 36 | Months | Needs lobby fill |
| 8 | [[rbx-genre-party-social]] | 4 | 2 | 4 | 32 | Months | Evidence thin |
| 9 | [[rbx-genre-survival-coop]] | 2 | 5 | 3 | 30 | Months | Big ceiling (99 Nights), heavy build |
| 10 | [[rbx-genre-tower-defense]] | 2 | 4 | 3 | 24 | Years (anime TD churns IP) | Unit content is the time sink |
| 11 | [[rbx-genre-roleplay-life-sim]] | 2 | 5 | 2 | 20 | Years | Content + moderation load |
| 12 | [[rbx-genre-battlegrounds-pvp]] | 1 | 4 | 2 | 8 | Months | Netcode, anti-cheat, animations |

How to use it: pick the top-scoring genre that also matches a theme you can art-direct; choose one in the top 5 when you want volume, and one from 6-7 when you want the horror lane.

**How portfolio studios pick and grow (what the sources actually say).**
- **Voldex** acquires established Roblox games with communities, since a community cannot be bought with a marketing budget; it runs three main titles (Brookhaven, Driving Empire, NFL Universe Football), builds a dedicated team per title (35+ on Brookhaven), moved Brookhaven from every two weeks to weekly updates, and shares learnings across games. Income sources it names: in-game revenue, creator rewards tied to engagement, rewarded video ads and billboards. Its VP of Growth says live-operating existing games is more predictable than original development **[src: Netinfluencer]**.
- **Do Big Studios** partners with or acquires games; its COO is quoted as only picking games he personally enjoys; after acquisition the studio focuses on optimization and global marketing; breakouts include Grow a Garden (partnered via Splitting Point) and Steal a Brainrot **[snip: IBTimes summary / src: GamesBeat]**. Note: attributions vary between sources; treat roles as reported, not audited.
- **Splitting Point** partnered with a 16-year-old creator when Grow a Garden had about 500 CCU, then ran weekly updates **[src: GamesBeat]**. Pattern: find a tiny loop that grows on its own and support it.
- **BIG Games** keeps Pet Simulator 99 on a weekly release slot (reported Saturdays) **[snip]**.
- Shared habit: a repeatable live-ops cadence, a kit of systems, and fast reaction to what is climbing.

**Trend-scouting routine (solo-sized) [rule].**
1. Weekly: open a live chart and note new entries and games with fast CCU growth; record date and CCU.
2. For each, ask: what is the loop in one sentence; what is the hook (theme, steal, rarity); can I build it in 1-2 weeks from my kit?
3. Change at least two things: theme, a mechanic twist, UI, and economy; build all art/names/audio fresh.
4. Soft-launch; read Creator Analytics retention signals (D1, D2-7, D8-28) **[src: Roblox newsroom 2026-06]**.
5. Kill or keep: if D1 is bad after a few hundred real sessions, fix onboarding once, then stop; if D1 is good but D28 falls, add depth or collection; Roblox's own advice is to define KPIs (D1/D7/D30, playtime, conversion, ARPPU) before building **[src: Recommended strategies]**.

**Platform direction that limits pure slop.** Roblox's discovery now measures retention over 28 days and splits play-through, session quality and spend; it says thumbnail-only attention is no longer rewarded as much **[src]**. A GamesRadar headline reports executives want fewer clickbait/cash-grab games and more evergreen ones **[snip, body unavailable]**. Practical read: a shipped kit game needs one real hook and a working D1-D7 loop, or discovery will starve it.

**Where borrowing ends.**
- Mechanics, loop structure and genre conventions are normal. A community DevForum post says ideas are not copyrightable **[snip, informal]**.
- Assets, names, logos, characters, UI art, audio, and map layouts are third-party IP. Roblox says it removes infringing content and may terminate repeat infringers; takedown is rights-holder driven, and Support told one DevForum poster third-party reports cannot be processed **[snip: IP guidelines / src: DevForum thread 2026-11-03]**. Press describes enforcement as reactive **[snip: Windows Central]**. Do not use that as a plan; clones also draw anger (Windows Central headline on indie devs) **[snip]**.
- Rule for a production pipeline [rule]: original names and art for every game; no Toolbox models of unknown origin; no anime/brand characters without a license; keep a one-line "what is new here" in each project's readme.
- Never reuse another game's mechanic in a way that also copies its economy values, texts or tutorial copy verbatim.

**Kit contents (what to build once).** Data/ProfileStore wrapper, receipts/shop, remotes with validation, UI primitives, odds-disclosure widget, round manager, zone/plot loader, event scheduler, analytics events, config values. See [[data-and-saving]], [[monetization-and-retention]], [[networking-and-security]], [[luau-patterns]].

## Gotchas
- Volume without a quality floor ships the same bug ten times; one dupe exploit in the kit is in every game. Verify the kit once, hard.
- A viral CCU number is not an income number; I did not find revenue data for any title.
- High-ceiling genres (farm-steal, simulator) are also the most cloned; being fourth to a trend is a weak launch.
- Gacha/odds and trading raise policy and ethics load: [[reward-schedules-and-gambling-ethics]].
- Bigger studios buy communities; solo devs cannot copy that move, only the live-ops cadence.
- Scores are my estimates (stated in the table); change them when real data comes in.

## Related
- [[rbx-genre-fishing-rng-idle]] — fastest clone cycle example
- [[rbx-genre-horror-asymmetric]] — infection-tag lane
- [[scoping-and-mvp-triage]] — cut rules for prototypes
- [[finishing-solo-projects]] — shipping habit
- [[monetization-and-retention]] — what the kit must include

## Sources
- Netinfluencer, How Voldex grows Roblox games: https://www.netinfluencer.com/how-voldex-grows-roblox-biggest-games-and-connects-brands-with-their-communities/ (read 2026-12-03)
- GamesBeat, Jandel interview: https://gamesbeat.com/janzen-madsen-interview/ (read)
- IBTimes, Do Big Studios: https://www.ibtimes.com/do-big-studios-creative-force-redefining-roblox-gaming-3777585 (snippet only)
- Roblox newsroom, discovery (2026-06): https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox (read)
- Recommended strategies: https://create.roblox.com/docs/get-started/strategies (read)
- DevForum, reporting guidance for ports and reuse of third-party assets (2026-11-03): https://devforum.roblox.com/t/clearer-reporting-guidance-for-suspected-ports-and-reuse-of-third-party-game-assets/4973120 (read)
- Roblox IP guidelines: https://create.roblox.com/docs/production/publishing/ip-guidelines (search result only)
- Windows Central, clones: https://www.windowscentral.com/gaming/how-roblox-theft-is-becoming-a-big-problem (headline only)
- PS99 cadence: https://holdtoreset.com/pet-simulator-99-updates-will-release-more-often (snippet only)
- Snapshot: https://endgametools.com/en/roblox/charts (read, 2026-12-03 15:10 UTC)
