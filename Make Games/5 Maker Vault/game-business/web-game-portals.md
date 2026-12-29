---
description: 'Where browser games earn and get players: Poki, CrazyGames, itch.io (and what is unverified for Newgrounds, Kongregate, Y8) with requirements, revenue models, exclusivity, SDK, launch stages and ranking signals. Read before building or porting a game for the web.'
tags: [game-business]
updated: 2026-12-03
---
# Web game portals

Labels: **(rule)** = the portal's own doc fetched 2026-12-03, **(vendor)** = third party that sells related services, **(unverified)** = could not confirm from a primary page. Portal terms are negotiated and change; confirm in the developer portal before signing anything. Export specs for engines: [[platform-export-specs]]; mobile-browser UI rules: [[mobile-web-patterns]].

## Recommendations
- Decide exclusivity BEFORE building the SDK integration: Poki exclusive and a multi-portal plan conflict (below).
- Design for play-within-seconds: every portal ranks on early engagement.
- Keep Steam and mobile stores out of the exclusivity fight (Poki states they are unaffected).

## How-to / examples
**CrazyGames (rule, docs.crazygames.com)**
- Flow: submit -> manual QA review -> Basic Launch (limited audience, 7-21 days, monetization off, external ads not allowed) -> Full Launch if metrics pass (needs full SDK implementation, monetization on, revenue share starts here).
- Basic Launch ends after 7+ days live and 500+ plays, or automatically after 21 days. Progression depends on average playtime, retention, conversion to gameplay and click-through rate (CTR counts for launches starting on or after 23 Nov 2026).
- Outcomes: all benchmarks met -> invited to Full Implementation; some met -> improve and re-run Basic Launch; most missed -> resubmit as a new game.
- Technical: initial download 50 MB or less; total 250 MB or less with the SDK (50 MB without); 1,500 files or fewer; SDK + gameplay-start event + mute setting for Full; ads only through the SDK; must work with AdBlock; Full requires landing directly in gameplay.
- SDK: video ads, banners, in-game purchases (selected games). Many engines; HTML5 fallback.
- Payouts: monthly once balance reaches EUR 100, by wire or PayPal (FAQ). Revenue-share percentage is not on the pages I read. Third parties report numbers (60% ads / 70% purchases in one vendor guide; others say negotiated per game): unverified, read the current developer terms PDF (files.crazygames.com, Aug 2025 version exists; I could not parse it).
- Exclusivity: FAQ says publishing elsewhere does not affect rev-share eligibility if you hold the rights.
- What performs (FAQ): fast load, clear goal, polished mechanics, play within the first minute. Ranking uses play count, average playtime, retention, conversion, feedback. Teens lean .io games, older players puzzle.

**Poki (rule + vendor)**
- Poki hand-picks games and limits daily releases; has an in-house QA, a playtesting tool and a "Poki Inspector" check (developers.poki.com).
- Revenue model per the developer guide: traffic you bring yourself earns 100% to you; traffic from Poki.com or Poki marketing splits 50/50 (the guide page as read by my fetcher; the deal-types page says terms are in the agreement, so confirm).
- Deal types: web exclusive (preferred) or non-exclusive one-time flat license fee with no rev share. Exclusivity covers browser/open web, Discord and YouTube Playables, not Steam, app stores or consoles; default term five years, "indicative" (deal-types page).
- Scale claim: over 100 million monthly active players in 2026 (State of Web Gaming report, 2026-06-25). Same report: 62% of web gamers bought or downloaded a game after finding it on the web; 74% of devs call publishing easy; 36% of devs say web lacks revenue. Poki sells the report, so read it as promotion.
- Ads-funded model: players do not pay, so revenue per player is ad revenue (inference).

**itch.io (rule, itch.io/docs/creators)**
- Cut: open revenue share default 10%, adjustable 0-100%, plus PayPal/Stripe fees ($0.30 + 2.9%). Payouts via PayPal or Payoneer, min $5, USD, ask about monthly to limit transfer fees; revenue available 7 days after purchase (up to 30). Direct-to-you payments make you merchant of record and VAT-responsible.
- HTML5: zip with index.html; 1,000 files max after extraction; extracted size 500 MB max; single file 200 MB max; file path 240 chars; iframe embed with fullscreen option; mark "Mobile Friendly" or players see a warning.
- Page: cover 315:250 (630x500 recommended); one genre + up to 10 tags; early access, pre-orders and project-goal crowdfunding supported. Page craft: [[mod-and-game-pages]].
- itch is distribution, not a traffic machine: discoverability comes from tags, jams and your own audience (inference; I could not read the browse/ranking doc, URL 404). Jams and devlogs: [[devlog-and-build-in-public]].

**Newgrounds, Kongregate, Y8 (unverified)**
- Newgrounds: wiki shows rev-share credits for collaborators date from when the site ran rev-share ads; current developer revenue share not confirmed. Fulp has said ad revenue fell and a $25 ad-free supporter plan was added (search summary).
- Kongregate: a search summary cites 70% of net revenue in a 2026 welcome program (and 25% ad share by default); not read from a primary page.
- Y8: needs a studio only for monetization (search summary). Treat all three as leads to check, not facts.

**Which one first (inference)**
1. Test the loop on itch.io HTML5 or CrazyGames Basic Launch: both give play counts, average playtime and retention cheaply.
2. If CrazyGames Basic Launch metrics pass, go Full; if Poki accepts and offers web exclusivity, compare the exclusive terms with CrazyGames' non-exclusive revenue before choosing, because exclusivity locks out the others for years.
3. Use the web version as a funnel to Steam or mobile (Poki report: 62% of web gamers later bought/downloaded something; self-reported).

## Gotchas
- Poki's 100%/50-50 split only applies per source of traffic; browser-only revenue is ads, not sales, so per-player money is small (inference).
- CrazyGames CTR is a new gate for restarts after 23 Nov 2026: thumbnail and title now affect whether you pass Basic Launch. Thumbnail craft: [[youtube-titles-thumbnails]].
- Engine size: Godot and Unity web exports can blow the 50 MB initial budget; trim assets and compress (see [[platform-export-specs]]).
- Do not fabricate "approved by Poki" claims; they hand-pick.
- Third-party "revenue share compared" blogs (Playgama, Cinevva) are vendors with their own portals or tools.

## Related
- [[platform-comparison]] — web versus Steam, mobile and Roblox.
- [[game-metrics-that-matter]] — playtime, retention, CTR portal ranking inputs.
- [[mobile-web-patterns]] — touch and viewport rules for web games.
- [[platform-export-specs]] — engine export settings.

## Sources (checked 2026-12-03)
- https://docs.crazygames.com/ and https://docs.crazygames.com/requirements/intro/ and https://docs.crazygames.com/faq/
- https://developers.poki.com/ and https://developers.poki.com/guide and https://developers.poki.com/guide/revenue-deal-types
- https://poki.com/blog/state-of-web-gaming-report-2026
- https://itch.io/docs/creators/payments , /html5 , /getting-started
- https://playgama.com/blog/business-faqs/poki-vs-crazygames-vs-gamedistribution-revenue-share/ (vendor, via search)
- https://app.cinevva.com/guides/publish-game-crazygames (vendor, via search)
- https://www.newgrounds.com/wiki/help-information/content-submission/project-system (via search)
