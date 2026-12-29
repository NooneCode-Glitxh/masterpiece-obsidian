---
description: 'How to price a paid PC game: where the market sits (median bestseller price, the $10-15 band), the comparables method, regional pricing, Steam discount and price-change rules, demos, itch.io pay-what-you-want and fees. Read before setting a price or planning a sale.'
tags: [game-business]
updated: 2026-12-03
---
# Pricing premium games

Premium = one upfront price. Free-to-play and Robux pricing live elsewhere ([[monetization-and-retention]]). Labels: **(rule)** platform doc, **(data)** measured, **(vendor)** author sells related tools, **(inference)** mine. General value-pricing psychology: [[pricing-and-value-for-makers]], [[behavioral-pricing-and-anchoring]].

## Recommendations
- Price from comparables, not from cost or hours worked.
- Short list of 2-3 candidate prices; if still stuck, take the highest (IndieBI, vendor).
- Never lock regional prices to defaults without a look.

## How-to / examples
**Where the market is (data)**
- GameDiscoverCo (Nov 2025, first-month sales of the top 50 new non-free Steam releases per month since Feb 2023): mean price down only about 2%, median down about 14% (revenue-ranked $23.70 -> $20.35). Cause given: many successful $5-15 indie games; charging above $25 is getting harder because players compare value to $10-15 titles. Only about 2 launches per week at $40+.
- Reading (inference): a solo game with a short loop sits naturally in $5-15; $20 is the stretch ceiling and needs the length and polish to justify it.
- Context for how many games compete: about 20,000 Steam releases in 2025 (counts vary 20,008-20,558 by tracker: howtomarketagame 2026-01-08); the 2025 median game revenue is about $249 by a third-party estimate (Gamalytic via 80.lv; not Valve data). Valve said at GDC 2026 that 5,863 games released in 2025 earned over $100,000.

**Comparables method (vendor: IndieBI guest post on Unity blog)**
1. Build a sheet from Steam "more like this", tag pages and Steam search: price, review count, review score, average playtime, discount history.
2. Match on genre AND length AND polish, not genre alone.
3. Pick 2-3 candidate prices; USD is typically 20-60% of global Steam revenue, so check regional split too.
4. Underpricing a game with demand can erase launch revenue (their example: $24.99 -> $19.99 loses about 20% of launch revenue).
- Friend-group games under $5 see heavy gifting, so low price can be intentional there (same source).

**Regional pricing (rule + vendor)**
- Steam supports 37 currencies in 4 region groups, with three built-in conversion methods; you can set each currency by hand (rule, /doc/store/pricing).
- Defaults lag currency moves (IndieBI example: Poland priced equal to Norway). Raising the lowest regional price points reduces gray-market key resale. Review regional wishlist splits and adjust on a schedule.

**Steam price and discount rules (rule, /doc/store/pricing, fetched 2026-12-03)**
- Valve reviews initial prices and changes, usually in 1-2 business days.
- Minimum base price equals the multi-variable conversion value of the $0.99 tier; lowest sale price is 50% below that (about $0.49).
- Price change: wait until 30 days after release (a launch pricing error can be fixed by contacting Valve). Raising any currency's price triggers a 30-day discount cooldown.
- Discounts: you generally cannot discount within 30 days of release; a launch discount can be submitted for release. After release or a launch discount ends there is a 30-day cooldown. Early Access to 1.0: request a price rise a couple of days before; a rise within 30 days means the launch discount won't apply.
- Wishlisters are emailed on discounts of 20% or more (rule, /doc/marketing/visibility). Seasonal sale entry needs the game released 30+ days before the event.
- After launch, discounting is the biggest revenue lever; the vendor claims a planned discount strategy can be over half of lifetime revenue. Treat as a vendor claim; the shape (sales matter) is consistent with Steam's visibility rules.

**Demos as pricing signal (vendor + data)**
- An evergreen demo, playtests and an active Discord are stronger demand signals than raw wishlist count; older wishlists convert worse (IndieBI). If demand looks weak, delay launch rather than raising price.
- Demo wishlist conversion medians: 16-19% of demo players (howtomarketagame, 2026). See [[steam-launch-playbook]].

**itch.io pricing (rule, itch.io creator docs)**
- Open revenue sharing defaults to 10% to itch (you can set 0-100%), plus PayPal/Stripe fees of $0.30 + 2.9%; a $10 sale at default nets $8.41. The $0.30 fixed fee hurts cheap prices, so itch recommends $2+. Details and payout rules in [[web-game-portals]].
- Early access, pre-orders and project-goal crowdfunding are built in.

## Gotchas
- Discount stacking mistakes: a price increase inside 30 days cancels the launch discount path.
- A 2-hour refund window means the first 2 hours decide returns; see [[game-metrics-that-matter]].
- Gray-market keys eat cheap regions; fix by raising the floor, not by banning.
- Do not copy another genre's price: a puzzle game rarely passes 2M lifetime Steam owners while crafting-survival often passes 10M (IndieBI), so audience size caps price tolerance too.
- I found no verified price-band-by-genre table; do not invent one. Build the comparables sheet per game.

## Related
- [[steam-launch-playbook]] — launch discount, Next Fest, wishlist timing.
- [[platform-comparison]] — itch, Steam, web and mobile fee models side by side.
- [[pricing-and-value-for-makers]] — value pricing in general.
- [[behavioral-pricing-and-anchoring]] — anchoring, price endings, decoys.
- [[monetization-and-retention]] — Roblox/F2P purchase design.

## Sources (checked 2026-12-03)
- https://newsletter.gamediscover.co/p/are-steam-game-prices-dropping-and (via GamesRadar and Steam Page Analyzer summaries in search)
- https://www.gamesradar.com/games/the-median-price-of-best-selling-new-games-on-steam-has-dropped-in-the-past-2-years-research-finds-charging-usd25-is-getting-trickier-as-players-compare-value-to-the-usd10-usd15-indie-titles
- https://unity.com/blog/how-to-price-your-game (IndieBI guest post, vendor)
- https://partner.steamgames.com/doc/store/pricing
- https://partner.steamgames.com/doc/marketing/visibility
- https://howtomarketagame.com/2026/01/08/how-many-games-were-released-in-2025/
- https://80.lv/articles/analysts-report-drop-in-game-revenue-on-steam-despite-growing-number-of-releases
- https://www.techspot.com/news/111663-game-developers-cash-steam-sees-5863-titles-earn.html
- https://itch.io/docs/creators/payments
