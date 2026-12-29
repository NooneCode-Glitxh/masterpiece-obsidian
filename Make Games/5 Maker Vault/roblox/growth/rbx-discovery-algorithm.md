---
description: 'How Roblox decides which experiences to show on Home (Recommended For You): the two stages, every named signal, the June 2026 switch to a 28-day view, what only counts from Home-acquired players, and what limits exposure. Read before changing anything because of "the algorithm".'
tags: [roblox, growth]
updated: 2026-12-03
---
# Roblox discovery algorithm

Labels: **[doc]** = Creator Hub page read 2026-12-03; **[post]** = Roblox DevForum/newsroom post read 2026-12-03; **[community]** = players/devs on forum threads, unverified; **[inference]** = my reading. Roblox publishes signal names and a relative-importance chart (image only), not weights. No formula exists; do not invent one.

## How-to / examples
**Two stages [doc].** Retrieval picks a subset of games a user might enjoy using engagement, retention, monetization. Ranking orders that subset per user. Signals from ads, curation, search, charts, friends, teleports, notifications and social links can speed up retrieval, and even a small player count can make a game eligible.

**Only Home-acquired players count in ranking [doc].** Ranking uses engagement/retention/spend of users who joined from Recommended For You. Users who arrived by ads, curation, friends, search or social media are excluded. So: a YouTuber spike or an ad burst does not by itself raise your Home ranking; what those players do after is not counted either. Practical read **[inference]**: outside traffic helps you get seen and feeds Charts/Search, but Home is earned by how Home-sourced players behave.

**Signals as of the 15 June 2026 change [post + doc].**
- Top tier: play-through rate (PTR: play after seeing the tile), first-play bounce rate (negative; measured as under 60 s and 61-180 s), play days per user (Day 1, Days 2-7, Days 8-28), playtime per user (capped at 60 min per user per game per day).
- Next tier: intentional co-play days (joins, invites, private servers), qualified play sessions per user, spend days per user, Robux spent per user.
- All are **per-user averages, not totals**. Roblox says this is why a small game with a hooked audience can still be recommended.
- The June change: window extended from 7 to **28 days**; QPTR removed; PTR and first-play bounce added. Roblox said short-term engagement was overweighted and favored click-bait thumbnails over lasting games.

**Explore then expand [doc].** Roblox shows a new user cohort your game; if that cohort engages and spends, you get more cohorts like it. A temporary PTR dip while impressions climb is normal.

**Where to watch it.** Creator Hub > Analytics > Acquisition > Home Recommendations. Roblox: impression drops usually follow drops in PTR, play days, playtime or a rise in bounce. Benchmarks on that page are comparison only and do not feed the algorithm [doc].

**Four things that move impressions [doc].** Your updates; Roblox algorithm changes; total Home traffic and seasonality (weekly, peaks Saturday; summer, back-to-school, holidays); competitors beating you on engagement.

**Retention first, then money [post, 6 Aug 2026 Roblox growth chief, live 20 Aug].** Low retention: fix first session, core loop, reasons to return. High retention: add fair monetization. Strong in only one still gets impressions; strong in both may get broader distribution.

**Other surfaces [doc/post].**
- Standout Games (renamed from Today's Picks, March 2026): hand-curated novel games, nomination form; separate from organic ranking.
- Live Events sort, Sponsored (Ads Manager), Search (semantic queries like "food games"), Discover charts/sorts, notifications.
- Gameplay video previews: tests reported +47% quality plays in Standout Games (May 2026) and up to +39% playtime from Recommended For You (tests May-July 2026); autoplay on Home from 29 July 2026; ranking unchanged. Videos need real current gameplay, no voiceover or lyrics ([[rbx-icons-thumbnails-and-titles]]).
- "Not interested" dismissals now feed discovery; stats in Acquisition > Overview (26 Mar 2026) [post].

**What limits exposure [doc].** Titles that lead with monetary giveaways; metadata/thumbnails that do not match gameplay; metadata or place files closely copying another game; default (auto) thumbnail makes a game ineligible for Home impressions. Dashboard banner shows reduced exposure (daily); appeal via Support > Discovery Content Quality > Quality Reduced Exposure with Universe ID.

**Content rating gates audience.** Maturity label affects Search, Home and Charts visibility. Horror usually lands at Moderate or above, which limits it to Select (9-15) plus standard (16+) accounts, not Kids ([[rbx-launch-playbook]]).

## Gotchas
- Older advice ("watch qualified play-through rate", "7-day retention window") predates 15 June 2026. QPTR still appears in the thumbnail-personalization table in the docs; whether personalization will switch to PTR was only "will be tested" **[post]**.
- A March 2026 "Deep play through rate" signal was announced **[post]**; the June post does not list it, so whether it is still separate is unverified.
- Forum reports of niche games losing about half their impressions with stable stats are **[community]**, one developer; not a Roblox statement.
- Roblox says stopping ads changed nothing for ranking; some devs in the 2 Oct 2026 thread report better Home performance after stopping ads. Unconfirmed either way **[community]**. Roblox also says ad-acquired users should not affect organic ranking and that ads are now spread through Recommended For You instead of one row.
- Impressions can drop after a campaign or feature because players who tried you move into their Continue row **[post]**: a trailing indicator, not a penalty.
- Roblox's own posts changed signals at least three times in 2026; re-read the live Discovery page before trusting this note after about March 2027.

## Related
- [[rbx-analytics-and-metrics]] — where each signal shows up and what to fix first
- [[rbx-icons-thumbnails-and-titles]] — the tile is what PTR measures
- [[rbx-live-ops-and-updates]] — keeping play days up across the 28-day window
- [[monetization-and-retention]] — onboarding and purchase flow that feed spend days
- [[game-metrics-that-matter]] — what the retention and engagement signals mean

## Sources (checked 2026-12-03)
- https://create.roblox.com/docs/discovery
- https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575 (15 Jun 2026)
- https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox
- https://devforum.roblox.com/t/how-we-are-improving-home-this-year/4502571 (Mar-Jul 2026)
- https://devforum.roblox.com/t/boost-your-discovery-by-building-games-people-want-to-play/4779042 (Aug 2026, community replies flagged)
- https://create.roblox.com/docs/production/promotion/content-maturity
