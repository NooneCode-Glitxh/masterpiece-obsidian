---
description: 'Roblox Creator Analytics: which dashboard answers which question, metric definitions, the order Roblox says to fix things, benchmarks rules, funnel events with exact API and limits, and a weekly review routine. Read before judging a game by numbers or adding tracking.'
tags: [roblox, growth]
updated: 2026-12-03
---
# Analytics and metrics

Labels: **[doc]** Creator Hub page read 2026-12-03; **[post]**; **[community]**; **[inference]**. Roblox publishes no D1/D7 target numbers on the pages read; numbers below that look like targets are from named developers.

## How-to / examples
**Dashboards [doc].** Analytics Home (watchlist up to 9 games, share links, avatar items); Overview (weekly change, benchmarks); Acquisition (new users by source, Home Recommendations tab, "not interested" stats); Retention; Engagement; Monetization; Insights (flags big DAU/new user/revenue moves); Funnels. Benchmark scorecards need 100+ DAU and update daily; they compare to similar games and do not affect ranking.

**Definitions [doc].** DAU = unique players who joined that day. Session time = total playtime / sessions. D1 retention = share of new users who played again after the first session ended (D7, D30 the same idea later). ARPPU = revenue per paying user. Payer conversion = share who pay.

**Roblox's fix order [doc].** D1 retention and session time first; then D7/D30; then payer conversion and ARPPU; only then push new-user acquisition. This matches what Home ranks ([[rbx-discovery-algorithm]]).

**Reading Home Recommendations [doc/post].** Check, in order: play-through rate, first-play bounce, play days (D1, D2-7, D8-28), playtime. Impression drops follow those. Updated 28-day signals were being added to this tab after 15 June 2026.

**Developer-stated targets (not Roblox).** Solo dev of Fantasy Forest (Nov 2022 postmortem): wanted 15%+ D1 and an 8-9 min average session at launch; moved session from about 9 to about 13 min by adding content, and growth followed (500 CCU in week 3, 1,000 at week 4, 2,000 at week 5) **[source: DevForum postmortem]**. One game, one era; treat as an example, not a benchmark.

**Funnel events [doc].** Server only, published games only (not Studio, not client).
```luau
local Analytics = game:GetService("AnalyticsService")
-- one-time funnel (onboarding), call on PlayerAdded for step 1
Analytics:LogOnboardingFunnelStepEvent(player, 1, "Spawned")
Analytics:LogOnboardingFunnelStepEvent(player, 2, "Survived first round")
-- recurring funnel (shop), needs a session id
local sid = HttpService:GenerateGUID(false)
Analytics:LogFunnelStepEvent(player, "ShopCheckout", sid, 1, "Opened shop")
```
- Up to 10 funnels with dashboard tabs; saved step expires after 180 days of no events; only the 10 most recent `funnelSessionId` values per user per funnel count.
- Repeated steps are ignored by the funnel but count against the global rate limit (no number given); skipped steps auto-complete earlier ones; filters apply to the first step only; cohorts are by entry date.
- Validate any step number a client tells the server; exploiters can spam fake events ([[networking-and-security]]).
- Start with onboarding: that is where most users are lost (Roblox). Reasonable steps for an infection round game **[inference]**: joined, saw lobby, first round started, survived 60 s, finished round, second round, bought/used first item.

**Experiments and Configs.** Roblox's onboarding docs point to Experiments for A/B testing tutorial steps and Configs for tuning values live ([[monetization-and-retention]]). Ad revenue is not counted in experiment revenue metrics ([[rbx-ads-and-sponsorships]]).

**Weekly routine (about 15 minutes) [inference].**
1. Overview: any Insight flag? 2. Acquisition > Home Recommendations: did PTR or bounce move since the last update? 3. Retention: D1 for the newest update's cohort vs the previous. 4. Funnel: biggest drop step. 5. Write one hypothesis and one change; do not change five things.
Log the update date next to each reading so cause and effect are not guessed.

## Gotchas
- Small samples: with a few dozen players per day, D1 swings wildly; wait for hundreds of new users before concluding **[inference]**.
- Weekly seasonality (Saturday peak, holidays, back-to-school) can look like a win or loss ([[rbx-discovery-algorithm]]).
- Ad cohorts and organic cohorts have different retention; compare them separately ([[rbx-ads-and-sponsorships]]).
- Analytics pages do not state data delays; ads plays/earnings can lag up to 48 h.
- Crashes on low-end phones inflate bounce **[community]**; check crash and device data before blaming design ([[performance]]).

## Related
- [[rbx-discovery-algorithm]] — what the Home tab numbers mean
- [[rbx-live-ops-and-updates]] — measuring each update against the last
- [[iteration-and-feedback-loops]] — turning numbers into a change loop
- [[monetization-and-retention]] — what to build once D1 is healthy
- [[game-metrics-that-matter]] — what retention and session numbers mean on any platform
- [[platform-comparison]] — how Roblox numbers stack up against other storefronts

## Sources (checked 2026-12-03)
- https://create.roblox.com/docs/production/analytics
- https://create.roblox.com/docs/production/analytics/funnel-events
- https://devforum.roblox.com/t/from-0-to-2000-players-in-4-weeks-fantasy-forest-launch-post-mortem/2044257
- https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575
