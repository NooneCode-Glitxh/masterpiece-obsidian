---
description: 'Roblox Ads Manager (sponsored tiles), objectives, bidding, minimums, reporting, ROAS and what Roblox reports about cost and lift, plus Rewarded Video and Immersive Ads for earning, and YouTuber sponsorship basics. Read before spending Robux or money on promotion.'
tags: [roblox, growth]
updated: 2026-12-03
---
# Ads and sponsorships

Labels: **[doc]** Creator Hub page read 2026-12-03; **[post]** Roblox DevForum post (Roblox marketing, not independent); **[community]**; **[inference]**. Spending money is a decision to make deliberately: never launch a campaign without a budget cap and a target metric.

## How-to / examples
**Ads Manager basics [doc].**
- Sponsored thumbnail tiles on Home and Search. Up to 10 creatives per campaign (16:9), shown evenly. Auto-bidding only: set budget (daily or lifetime) and duration; Roblox picks the bid. No stated minimum budget.
- Objectives: **Plays** (people likely to start a session); **Earnings** (limited, people likely to spend; has ROAS reporting); **Qualify for Kids and Select** (Engagement objective, beta; prioritises players counting toward the Highly Engaged Players threshold; not auto-paused, run 3-5 days before judging) **[post]**.
- Needs age 13+, verified email; adding a card needs 18+; Robux can be converted to Ad Credits at 13+. Group games need the group ad permission. Recent/Lapsed audiences need 10,000 recent / 20,000 lapsed players.
- Campaign moderation about 24 h (queues "minutes" per Oct 2026 post). Cancel up to 6 h before start. Fraud refund check 14 days after the end date.
- Reporting columns: Spent, Impressions, Clicks, Plays, CPP, Playtime, Earnings (Robux and USD), ROAS. Impressions and clicks real time; plays and earnings can lag up to 48 h. New-user attribution up to 30 days.
- Launch data: read the campaign through `GetJoinData` so you can compare ad cohorts ([[rbx-analytics-and-metrics]]).

**What Roblox reports about results [post], not independently verified.**
- Sept 2025: cost per play down over 71%; a player "for under $0.01"; typical advertisers +150% impressions, +24% plays, +16% playtime; 1 Ad Credit costs 263 Robux (was 285).
- Oct 2026: incrementality tests on 21 Plays campaigns: median +14% lift in play sessions, +10% in D7 retained users. Earnings objective: of games that reinvested up to 4% of earnings, nearly two in three reached ROAS above 100%; one case study spent $250/day for a stated 277% return. Those are Roblox-selected examples; games in the sample had ARPU of at least 6 Robux.

**Is it worth it for a solo horror dev? [inference].** Order of operations that the evidence supports: (1) fix D1 and session length first; Roblox's own analytics page says improve D1 and session time before driving acquisition ([[rbx-analytics-and-metrics]]); (2) run a small Plays test only when the tile and first 5 minutes are stable, so paid players do not teach the algorithm a bad cohort (Home ranking ignores ad-acquired users but bounce still wastes the spend); (3) judge by D1 and D7 of the ad cohort, not by plays. A solo dev reported in 2022 that ads alone no longer brought significant players and stopped ads to build content; his growth came from engagement ([[rbx-launch-playbook]]). Another view: Wonder Works says it never pays for users and that sponsored tiles have declined **[source: HackerNoon / DevForum roundtable]**.

**Earning from ads in your own game (no cost).**
- *Rewarded Video*: available to ads-eligible creators since 11 Nov 2025. Needs public unrestricted experience over 2,000 unique monthly visitors, ID-verified 13+, 2FA, completed maturity questionnaire. Enable in Studio Game Settings > Monetization; reward must be a developer product (not Robux); check `GetAdAvailabilityNowAsync` before showing the button; ad revenue is not in ARPU/ARPPU experiment metrics **[post]**.
- *Immersive Ads*: eligibility tab in Creator Hub; eligibility does not guarantee ads are served **[post]**.
- Both now show in Ads Manager ROAS reporting. Roblox states an aim of 5-10% revenue growth for creators using its ads products **[post]**.

**YouTuber/influencer sponsorship.**
- Small creators (about 1k-10k subscribers) often play for free **[community]**; paid placements are expensive with mixed results **[community]**. Prefer non-cash deals: items, codes, early access, a tournament, a partnership instead of one-off pay (Wonder Works/KreekCraft roundtable). Pitch format and etiquette: [[creator-outreach]].
- Video Stars: Roblox program needing 10,000 followers and 300+ average live CCV over 6 months to apply, English/Spanish/Portuguese/German content; members can earn Creator Rewards ([[rbx-earning-and-devex]]). Source: official influencer page via search **[page not fetched]**.

## Gotchas
- Docs call the bid unit CPM in one place and the UI says cost per play **[community]**; trust the reported CPP, not the label.
- Whether stopping ads helps organic Home is disputed ([[rbx-discovery-algorithm]]).
- Ad Credit price (263 Robux) and eligibility numbers changed within a year; re-read before budgeting.
- Group-owned ad accounts cannot take over existing campaigns.
- Kids and Select engagement objective can cost more than Plays and does not stop itself.

## Related
- [[rbx-discovery-algorithm]] — why ad-acquired users are excluded from Home ranking
- [[rbx-analytics-and-metrics]] — read ad cohorts and ROAS honestly
- [[rbx-launch-playbook]] — when (if) to buy traffic
- [[creator-outreach]] — emailing creators
- [[monetization-and-retention]] — shop flow that makes Earnings campaigns possible

## Sources (checked 2026-12-03)
- https://create.roblox.com/docs/production/promotion/ads-manager
- https://devforum.roblox.com/t/ads-for-creators-rdc-recap-and-what%E2%80%99s-next/3929106 (10 Sep 2025)
- https://devforum.roblox.com/t/ads-manager-rdc-recap-earnings-roas-reporting-incrementality/4909790 (2 Oct 2026)
- https://devforum.roblox.com/t/rewarded-video-ads-are-now-available-to-all-ads-eligible-creators/4063278
- https://devforum.roblox.com/t/roblox-kids-and-select-global-launch-upcoming-updates-to-eligibility-ads-manager-and-expedited-review/4685717
- https://devforum.roblox.com/t/level-up-designing-for-youtube-engagement-roundtable-ft-kreekcraft-and-wonder-works-studio/1781335
- https://devforum.roblox.com/t/how-to-contact-youtubers-or-influencers/3889172 (community)
- https://influencers.roblox.com/requirements (via search result only)
