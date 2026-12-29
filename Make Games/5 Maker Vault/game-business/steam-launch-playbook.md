---
description: 'Steam launch mechanics and data for a solo dev: Steam Direct fee and timing rules, store page assets, how players actually judge a page, wishlist benchmarks (and the June 2026 Popular Upcoming change), Next Fest medians, wishlist-to-sales ratios, launch discount rules. Read before creating a Steam page or planning a release date.'
tags: [game-business]
updated: 2026-12-03
---
# Steam launch playbook

Labels: **(rule)** = Steamworks doc fetched 2026-12-03, **(data)** = a measured study, **(opinion)** = a practitioner's judgment, **(inference)** = mine. Steam numbers go stale fast; every figure has a date or source. Steam page copy and capsule art follow the same craft as [[mod-and-game-pages]].

## Recommendations
- Start the Steam page early (see timeline below); a page is the thing every creator, festival and wishlist points to.
- Treat wishlist targets as rough bars, not rules: Zukowski himself calls them estimates (below).
- Verify any rule against Steamworks before acting; docs change.

## How-to / examples
**Getting on Steam (rule, partner.steamgames.com/steamdirect)**
- Steam Direct fee: $100 per product, non-refundable but recouped once the product has at least $1,000 adjusted gross revenue.
- Required: sign paperwork, pay the fee, bank + tax + identity verification (name on bank account must match legal ID), build page, upload build, set price, pass Valve review.
- Valve's own time estimates: paperwork/bank/tax 15-30 days; store page or build review 1-5 days; 21-day wait after paying the fee (first few titles); "coming soon" page public at least 2 weeks before release.
- Store page review typically 3-5 business days; submit 7+ days before you want it live (rule, /doc/store/releasing). Release is manual: you click Release App. Needs the "Publish app changes" and "Manage pricing and discounts" permissions.
- Revenue share: reported as 30%, 25% beyond $10M, 20% beyond $50M (Game Developer, 2018; the article does not say outright that the tiers are marginal, and I found no current Steamworks page stating them). For a solo dev treat it as 30%.
- Refunds: 14 days and under 2 hours played, any reason (Steam refund page via search); a game whose first 2 hours are weak refunds.

**Page assets (rule, /doc/store/assets/standard)**
- Header capsule 920x430, small capsule 462x174, main capsule 1232x706, vertical capsule 748x896; at least 5 screenshots, each 1920x1080 or larger, 16:9.

**How players actually judge your page (data: 7 heavy Steam buyers observed 30+ min each, Game Developer "How Steam users see your game"; small sample, heavy-buyer bias, undated in my fetch)**
1. Capsule makes them hover; the hover tooltip shows the first 4 screenshots and top 5 tags, not the trailer.
2. They click only if genre fits their favorites. Genre fit drives everything.
3. On the page: screenshots, tags, short description (they scanned for action verbs), then negative reviews. Long description mostly skipped; most skipped trailers.
4. Typical wishlist decision: about 1 min 45 s on the page. Tags they skipped: generic ones ("Indie"); "poison pill" tags (MMO, permadeath, tower defense for some) end consideration.
- Practical read (inference): the first 4 screenshots must show genre clues (UI, camera, palette). Fill all tag slots with real genre tags. Zukowski (via search summaries): get all the tags, and if budget is short, pay for the capsule before a trailer or ads.

**Wishlist benchmarks (opinion + data, mixed ages)**
- Zukowski's old rule: about 7,000 wishlists minimum at launch; if stuck near 3,000 after 6+ months of effort, release and move on (howtomarketagame archive post, originally 2022, archived 2026-06-25 as out of date).
- June 2026: Valve launched a Personal Calendar and raised the Popular Upcoming bar from roughly 7,000 to roughly 100,000 wishlists (howtomarketagame, 2026-06-25). So the old "get on Popular Upcoming" plan mostly no longer applies to a solo dev; the Calendar gives some pre-launch front-page time instead (I could not read the detail of that post). Steamworks says wishlists are otherwise not a factor in algorithmic visibility.
- Wishlists convert via email: Steam emails wishlisters at launch and on a discount of 20% or more (rule, /doc/marketing/visibility).
- Launch-week ratio (data, GameDiscoverCo, April 2024): median first-week sales are about 0.2x of launch wishlists (0.17x for games over 10k). Year 1 revenue is a median 3.16x week 1; year 2 total 4.2x week 1 (games from 2020-2023). A later GameDiscoverCo cut reports first-month sales per wishlist fell from 0.45 (2020-22 games) to 0.22 (2023-25) (via search summary, not read in full).
- Example outcomes (data, Alinea, Feb 2026, all four games had demos): wishlist-to-buyer 1.3% to 5.5% depending on game; YAPYAP ($8) about 800K sold, The Midnight Walkers ($16) under 50K.

**Next Fest (data, howtomarketagame Feb 2026 benchmarks, updated 2026-04-08)**
- Median wishlists earned during the fest by wishlists the day before: 0-999 -> 322 (n=71); 1,000-9,999 -> 1,006 (n=60); 10,000-99,999 -> 5,215 (n=36); 100,000+ -> 12,882 (n=7).
- Demo players who wishlisted: median 16.3% (Feb 2026), 19.3% (June 2026 sample); about 20% is "good". Zukowski says do not over-read it (howtomarketagame, 2026-06-30).
- Advice there: aim for roughly 2,000+ wishlists before Next Fest; release the demo well before the fest, not as a last-day shadow drop; separate demo page helps for feedback.
- Calendar (rule, Steamworks upcoming events, fetched 2026-12-03): Next Fest June 14-21, 2027 open for registration; the Feb 22-Mar 1, 2027 edition is listed as cancelled. Eligibility: unreleased game with a playable demo. Themed fests in 2027 (Shop Keeper Fest, Couch Co-Op Fest, Rhythm Fest, Racing Fest, etc.) take discounted, free, Coming Soon and demo games; seasonal sales need the game released 30+ days before. Winter Sale 2026 is Dec 17 - Jan 4.

**Release-date logic (inference from the rules above)**
- Pick a date after a festival where the demo ran (pre-fest wishlists are the strongest predictor of fest results, Spearman 0.825, same source) and after the 30-day post-release discount gap passes before a seasonal sale.
- Avoid dates against big releases: new releases enter a pool that favors titles with fewest views since release, and "New and Trending" can end fast when many popular titles ship together (rule, /doc/marketing/visibility).

**Launch discount (rule, /doc/store/pricing)**
- A launch discount can be submitted to take effect at first release; otherwise you generally cannot discount within 30 days of release. A price increase starts a 30-day discount cooldown. Price changes should wait 30 days after release. Details in [[pricing-premium-games]].

## Gotchas
- The 7,000 figure is everywhere online and is now out of date for Popular Upcoming. Check the date of every wishlist guide.
- Wishlists are interest, not purchases: the observed study saw dozens of wishlists and zero purchases in session. Quality of wishlist matters more than count (GameDiscoverCo; see [[game-metrics-that-matter]]).
- Reviews below 40% positive make a game less likely to be featured (rule). Refund-heavy first two hours hurt.
- The "$1 per wishlist from ads" figure is one author's experience (howtomarketagame archive), not a benchmark.
- Every number above is Steam, mostly premium PC; none transfers to Roblox, mods or web ([[platform-comparison]]).

## Related
- [[pricing-premium-games]] — what to charge and how discounts interact with launch.
- [[community-to-customers]] — where the first wishlists come from (creators, Discord, press kit).
- [[game-metrics-that-matter]] — wishlist velocity, demo conversion, what to track.
- [[mod-and-game-pages]] — the page-writing craft for itch and Roblox, same skeleton.
- [[youtube-titles-thumbnails]] — trailer and thumbnail craft.

## Sources (checked 2026-12-03)
- https://partner.steamgames.com/steamdirect
- https://partner.steamgames.com/doc/store/releasing
- https://partner.steamgames.com/doc/store/assets/standard
- https://partner.steamgames.com/doc/store/pricing
- https://partner.steamgames.com/doc/marketing/visibility
- https://partner.steamgames.com/doc/marketing/upcoming_events
- https://www.gamedeveloper.com/business/valve-creates-new-rev-share-tiers-to-give-big-sellers-a-break
- https://www.gamedeveloper.com/business/how-steam-users-see-your-game
- https://newsletter.gamediscover.co/p/revealed-the-state-of-steam-wishlist
- https://howtomarketagame.com/2025/03/26/benchmarks-how-many-wishlists-can-i-get-from-steam-next-fest/
- https://howtomarketagame.com/2026/06/30/nobody-plays-demos-and-that-is-ok/
- https://howtomarketagame.com/2026/06/25/archive-how-many-wishlists-should-i-have-when-i-launch-my-game/
- https://howtomarketagame.com/2026/06/25/how-the-steam-personal-calendar-affects-your-launch/
- https://alineaanalytics.substack.com/p/wishlist-to-buyer-conversions-for
- https://store.steampowered.com/steam_refunds (via search summary)
