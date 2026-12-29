---
description: 'Among Us, Fall Guys, Lethal Company, Peak and R.E.P.O. as case studies in social and streamer-driven multiplayer: team size, dev time, price, launch spikes, server lessons and published or estimated sales. Read before building a co-op or party game or planning for a launch spike.'
tags: [game-postmortems, multiplayer, party, co-op, streamers]
updated: 2026-12-03
---
# Multiplayer party and co-op games

Tags: [src] read on the page, [secondary] press, [est] estimate with tool, [snip] search snippet only.

## How-to / examples

| Game | Team and time | Why it spread | Numbers |
|---|---|---|---|
| Among Us | Small studio (Innersloth); released 2018, boom mid-2020 [secondary] | Streamers and friend groups; the argument is the game | Twitch viewers watched over 221M hours in Q4 2020 [snip: Sportskeeda]. Detail: [[genre-social-deduction-party]] |
| Fall Guys | Mediatonic; launched Aug 2020 on PC and PlayStation Plus [secondary] | Silly, easy to watch, easy to join | 650,000 concurrent at peak, 8x projected [src: GDC 2024 talk listing]; over 11M copies on Steam [secondary: Microsoft Azure story] |
| Lethal Company | One person, released 23 Oct 2023 | Funny deaths, proximity voice, streamers retelling | CCU about 611 launch day to about 43,268 a few weeks later [secondary]. Sales in [[gpm-solo-breakout-hits]] |
| Peak | Aggro Crab plus Landfall; began as a month-long jam; about 12-13 on the Aggro Crab side [secondary] | Co-op climbing where friends rescue each other; cheap | 1M in 6 days, 2M in 9 days, over 5M in under a month, 10M by mid-Aug 2025 [est: Aliena Analytics], 11M [secondary: GamesRadar] |
| R.E.P.O. | Semiwork, small Swedish studio [secondary] | Physics co-op horror with proximity voice; Early Access 26 Feb 2025, $9.99 | Peak 230,645 CCU on 16 Mar 2025 [secondary: Game*Spark]; 3.1M copies and $25.5M [est: Gamalytic], or 1.5M and $10.7M [est: VG Insights] |

## Details

**Fall Guys.** Servers broke on launch day. Mediatonic's notice said they "underestimated the number of jellybeans" [src: Steam notice via press]. They paused PS4 account creation to slow the flood and moved to Azure services [secondary]. The PlayStation Plus launch was meant to fill servers. The engineer talk "Terminal Velocity" covers matchmaking, login and profile storage at that scale [src: GDC 2024 listing; slides not read]. Lesson: load-test for 8x your guess, and have a way to throttle sign-ups.

**Peak.** The devs said they planned to go on vacation after release, then it sold 1M in a week (PC Gamer headline) [snip]. It came from a bet between the makers of Content Warning and Another Crab's Treasure, and the pair of studios had burned out making bigger games (headline) [snip]. Their takeaway: smaller projects can work, and "we're not going to continually have a graph go up" [snip: GamesRadar]. Planning for a decline after the spike is part of the plan.

**R.E.P.O.** Semiwork spent six years on its earlier game, Voidigo, took about three weeks off, then told themselves "let's just fail quickly" [secondary: GamePressure]. The first idea was a single-player cleaning game; they tried moving-company and tax-collector ideas and then made it multiplayer, which was the turning point. About 96% positive Steam reviews [secondary]. One source says February 2024 for launch; the other sources and the CCU dates point to 2025, so 2025 is used here. The sales estimates disagree by 2x (1.5M vs 3.1M), so never quote one as the number.

**Lethal Company** appears in more detail in [[gpm-solo-breakout-hits]].

## What these share

- Proximity voice or a shared chat makes the funny moments. Players make the content, streamers clip it.
- Cheap price: R.E.P.O. $9.99; Peak's price not confirmed.
- Short sessions with a failure that is funny to watch.
- A friend can join in one step. Zero account friction.
- Small teams, short builds, big spikes. Peak started as a jam and R.E.P.O. as a "fail quickly" project.

## What a small team can use

- A browser party game: room code, no account, host-less timers. See [[genre-social-deduction-party]].
- Roblox co-op: the same recipe works (Doors, 99 Nights). See [[rbx-genre-horror-coop]].
- If a spike lands, the game needs a server scaling plan and a clip-friendly moment.

## Gotchas

- Estimates from Gamalytic and VG Insights differ a lot. State the tool.
- Streamer-driven games decay fast; plan an update within weeks.
- Voice chat brings moderation. Quick chat (Among Us) is a cheap fix.

## Related
- [[genre-social-deduction-party]] — design detail
- [[rbx-genre-party-social]] — Roblox party games
- [[rbx-genre-horror-coop]] — co-op horror on Roblox
- [[gpm-solo-breakout-hits]] — Lethal Company
- [[gpm-patterns]] — streamer appeal, cadence
- [[creator-outreach]] — how to reach streamers

## Sources
- https://www.pcgamer.com/au/fall-guys-is-out-now-but-the-servers-are-taking-a-beating/ — Fall Guys launch, snippet, checked 2026-12-03
- https://developer.microsoft.com/en-us/games/articles/2021/11/record-breaking-fall-guys-scales-faster-with-azure/ — 11M on Steam, snippet, checked 2026-12-03
- https://media.gdcvault.com/gdc2024/Slides/GDC+slide+presentations/Jones_Edwin_Terminal_Velocity_Lessons.pdf — GDC 2024 slides listing, not read, checked 2026-12-03
- https://www.pcgamer.com/games/survival-crafting/peak-devs-were-ready-to-go-into-vacation-mode-after-releasing-it-but-then-it-sold-1m-copies-in-the-first-week-that-quickly-became-a-pipe-dream — Peak, headline, checked 2026-12-03
- https://gamesradar.com/games/co-op/after-a-few-months-of-work-led-to-11-million-copies-sold-on-steam-peak-devs-embrace-what-many-companies-refuse-to-learn-were-not-going-to-continually-have-a-graph-go-up — 11M, headline only, checked 2026-12-03
- https://respawn.outlookindia.com/gaming/gaming-news/from-game-jam-to-10-million-units-indie-hit-peak-success — 10M by Aliena Analytics, snippet, checked 2026-12-03
- https://www.gamepressure.com/newsroom/lets-just-fail-quickly-how-a-game-meant-to-flop-became-a-steam-hi/z07dad — R.E.P.O. origin, read 2026-12-03
- https://wnhub.io/news/indie/item-47358 — R.E.P.O. sales estimates, snippet, checked 2026-12-03
- https://www.gamespark.jp/article/2025/03/18/150477.html — R.E.P.O. peak CCU, snippet, checked 2026-12-03
