---
description: 'Which numbers to watch for a small game and what they mean: retention D1/D7/D30, session length, DAU/MAU, wishlist velocity and conversion, demo-to-wishlist, refunds, portal ranking inputs, with cited benchmarks only (mobile vs PC separated). Read before adding analytics or judging whether a game is working.'
tags: [game-business]
updated: 2026-12-03
---
# Game metrics that matter

Labels: **(data)** = cited study, **(rule)** = platform doc, **(inference)** = mine. Benchmarks here are only the ones I could read from a source; where a source did not give a number it says so. Mobile benchmarks do not apply to Steam or Roblox; Roblox retention targets are in [[monetization-and-retention]].

## Recommendations
- Track few numbers, tied to one decision each.
- Compare to your own previous build first, to benchmarks second.
- Before tracking players, check privacy rules and disclose it (see [[threat-modeling-lite-for-solo-devs]] for the data-handling mindset).

## How-to / examples
**Retention (data: GameAnalytics 2026 Mobile and PC Benchmarks, 2025 data, via Dmitriy Byshonkov's summary 2026-06-04, sponsored post; mobile n=16,262 games with 1,000+ MAU, PC n=3,582 games with 100+ MAU)**
- Mobile D1: top 25% just above 30%, top 10% about 40%, top 1% 64-68%; median not stated in the summary (a separate summary of 2025 data gives about 22%, secondary). D1 fell in 2025 versus 2024.
- Mobile D7: median just under 4%; top 25% 6-7%; top 10% 11-12%; top 1% above 25%.
- Mobile D30: median 0.69-0.79%; top 25% about 1.6-1.8%; top 1% 13-15%.
- PC D1: top 25% 15-16%; top 1% 50-60%. PC D30: top 10% about 2.5%; top 1% about 10%. PC medians for D1/D7/D30 are not given in the summary.
- How to read: D1 tells you if the first 5 minutes work; D7 whether there is a reason to return; D30 whether it is a habit. D1 up and D7 flat means onboarding fixed but no mid-game pull.

**Engagement (same source)**
- PC median daily playtime 32-33 min; top 25% 70; top 10% 120. PC median session 18 min; sessions per day median 1.65-1.7. PC DAU/MAU median 4-5%, top 10% over 13-15%.
- Mobile session length top 25% about 5.2 min; top 10% about 8 min; sessions per day top 25% 5.3-5.7.
- Use: compare your average session to your game's natural loop length (a roguelike run, a puzzle level), not to these.

**Steam funnel metrics**
- Wishlist velocity: wishlists added per week, plus the two-week count before a festival (Spearman 0.82 with Next Fest wishlists, howtomarketagame Feb 2026). Track weekly after each creator mention, demo release, or post to see what moved it.
- Demo play-to-wishlist: median 16.3% (Feb 2026) and 19.3% (June 2026 sample); 30th-70th percentile 12-20% and 15.9-23.2%. Zukowski says do not over-optimize it (2026-06-30). Thresholds in [[steam-launch-playbook]].
- Page conversion (played and wishlisted / total wishlists) 20-30% for games with 1,000+ wishlists (same benchmarks post).
- Wishlist-to-sales: median first-week 0.2x launch wishlists, month 1 1.39x week 1, year 1 3.16x week 1 (GameDiscoverCo, April 2024). See [[steam-launch-playbook]].
- Wishlist quality beats count: older wishlists convert worse and engaged playtesters buy more (IndieBI, vendor).
- Refunds: 14 days, under 2 hours (rule). Steam Back-end shows refund data in Steamworks (inference; I did not open reporting docs).
- Review score: below 40% positive makes a game less likely to be featured (rule).

**Web portal metrics (rule, CrazyGames FAQ and docs)**
- Ranked on play count, average playtime, retention, conversion to gameplay, CTR (CTR counted for Basic Launch starts on or after 23 Nov 2026). Basic Launch needs 500+ plays in 7-21 days. Build these into your own analytics before submitting.

**What to log in a prototype (inference)**
- Per session: start time, length, how far they got, where they quit (last screen or level), and a count of restarts. Per new player: whether they reached the first success in 2 minutes. That alone answers D1 questions without a big SDK.
- Use event names you could read in a spreadsheet; export to CSV; look at 20 sessions before building dashboards.

## Gotchas
- Mobile benchmarks come from games with 1,000+ MAU; a tiny test has no benchmark. PC sample is 100+ MAU.
- Retention medians in the sources conflict (D30 under 1% vs under 3%); use your own trend.
- Wishlist counts include inactive and wrong-audience users; do not read 2,000 wishlists as 2,000 buyers (0.2x median first week).
- Funnel thinking has limits on Steam: Zukowski argues players do not "burn out" on exposure and a small group of heavy samplers drive visibility (theory, "totally made up" numbers by his own words).
- Do not copy Roblox-style D1/D7 targets to premium games; the loops differ.

## Related
- [[steam-launch-playbook]] — where the Steam numbers are used.
- [[playtesting-for-indies]] — qualitative signal beside the numbers.
- [[web-game-portals]] — how portals gate on these metrics.
- [[monetization-and-retention]] — Roblox funnels and onboarding targets.
- [[iteration-and-feedback-loops]] — acting on what you measure.
- [[rbx-game-factory-playbook]] — the Roblox keep-or-kill cycle that runs on these numbers
- [[math-statistics-for-small-data]] — small samples and noisy player counts

## Sources (checked 2026-12-03)
- https://gamedevreports.substack.com/p/gameanalytics-mobile-and-pc-game
- https://newsletter.gamediscover.co/p/revealed-the-state-of-steam-wishlist
- https://howtomarketagame.com/2025/03/26/benchmarks-how-many-wishlists-can-i-get-from-steam-next-fest/
- https://howtomarketagame.com/2026/06/30/nobody-plays-demos-and-that-is-ok/
- https://docs.crazygames.com/ and https://docs.crazygames.com/faq/
- https://partner.steamgames.com/doc/marketing/visibility
- https://unity.com/blog/how-to-price-your-game (vendor)
