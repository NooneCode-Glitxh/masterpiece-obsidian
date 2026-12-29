---
description: 'Side-by-side of where a solo dev can sell or monetize a game: Steam, itch.io, Epic, web portals, Roblox, mobile stores and consoles, with the platform cut, entry cost, how players find you and effort, plus a fit table by engine. Read when deciding where a new game should live.'
tags: [game-business]
updated: 2026-12-03
---
# Platform comparison

Labels: **(rule)** = platform doc fetched 2026-12-03, **(data)** = measured, **(inference)** = mine, **(unverified)** = not confirmed from a primary page. Cuts change, so recheck before committing. Roblox growth tactics live in the Roblox notes; here Roblox appears only as a money model.

## Recommendations
- Pick the platform from how the game is played (session length, controls, solo or social), not from where you already have an account.
- One lead platform per game; ports are a second project (same rule as [[scoping-and-mvp-triage]]).
- Use the cheap-to-test platform first (web or itch), then the one that pays.

## How-to / examples
| Platform | Cut taken | Entry cost / gate | How players find you | Solo-dev effort |
|---|---|---|---|---|
| Steam | 30% (reported 25% over $10M, 20% over $50M: Game Developer 2018) | $100 per game, recouped after $1,000 revenue; 15-30 days paperwork; 2-week coming-soon rule (rule) | Own marketing: wishlists, festivals, creators; Steam visibility pools. Heavy competition: about 20,000 releases in 2025 | High: page, capsules, builds, Next Fest, community |
| itch.io | 10% default, adjustable 0-100%, plus processor fee (rule) | Free; tax interview for payouts | Tags, jams, your own audience; small organic traffic (inference) | Low: upload and write a page |
| Epic Games Store | 0% on first $1M per product per year, then 12% (Epic, from 2026 resets each Jan 1) | Curated application (inference; not read) | Curated store; little organic for unknown games (inference) | Medium: separate build + review |
| Web portals (Poki, CrazyGames) | Ad rev share set per deal: Poki 50/50 on its traffic, 100% on yours (guide); CrazyGames not published (unverified) | Free; review/QA; exclusivity on Poki | Portal's own traffic: Poki claims 100M monthly players | Medium: tiny builds, SDK, fast onboarding |
| Roblox | Devs paid in Earned Robux, cashed at $0.0038 per Earned Robux (30,000 = $114; $0.0054 for some US 18+ purchases); platform fee not stated on the DevEx page (rule) | Free; 13+; 30,000 Earned Robux minimum, tax form | Roblox discovery + in-experience ads; very large built-in audience | Medium: Luau, servers, live ops ([[monetization-and-retention]]) |
| iOS App Store | 15% under $1M annual proceeds (Small Business Program), 30% above (rule) | Developer program fee (not confirmed on page I read) | Store search + paid user acquisition | High: UA cost, review, retention |
| Google Play | 15% on first $1M, 30% above; subs 15% (rule; programs can go lower; 20-25% rates for new/existing installs in some regions with other rules) | Registration fee (not confirmed) | Store search + paid UA | High |
| Xbox / Switch | not confirmed | ID@Xbox: no application, certification or publish fees (Microsoft); Nintendo program free but dev kits cost a few hundred dollars each (2026 guide, vendor); porting studios say you need a registered company | Platform stores; little organic | Very high for a first game |

**What a Steam release looks like in numbers (data/inference)**
- 2025: about 20,000 games; third-party median revenue about $249; Valve said 5,863 games earned over $100,000 (GDC 2026). Alinea estimates indie was about 25% of Steam revenue and only about 300 indie games passed $1M. Treat all as estimates; sources in [[pricing-premium-games]].
- So Steam pays a few and the rest earn near nothing; the lever is a clear genre hook plus an audience you can reach outside Steam.

**Fit by engine (inference)**
- Godot: web export works but size budgets bite (CrazyGames 50 MB initial); Steam, itch, mobile fine; console needs a porting route (I found no verified Godot console guidance; check Godot docs). See [[platform-export-specs]].
- Unity: web, Steam, mobile and consoles all supported; heavier builds for web.
- Roblox: only Roblox; fastest path to a built-in audience but the game cannot leave the platform.
- Browser games: portals plus itch; fast iteration, ads money. Poki's report says porting a Unity game to web can take 1-2 hours for the build, with real work in size and controls.
- Minecraft mods: no direct sales; money is donations or work for hire (see [[mod-and-game-pages]]).

**Game type -> likely home (inference from the sources, not measured)**
- Short-session, one-hand, instantly readable (.io, puzzle, arcade): web portals first; CrazyGames says teens favor .io, older players puzzle.
- 5-20 hour single-player with a clear genre (roguelike, cozy, deckbuilder, horror): Steam, with demo and Next Fest.
- Social, friend-group, replayable (obby, tycoon, hangout): Roblox; money is passes and products.
- Quick jam-sized experiments: itch.io.

## Gotchas
- "Free to list" is not free to win: Steam's real cost is marketing time, not $100.
- Poki exclusivity spans years and the whole open web (plus Discord, YouTube Playables) but not Steam, app stores or consoles.
- Mobile cuts look good (15%) but user acquisition costs are the real wall (no cited number; do not assume).
- Platform fees on subscriptions and in-app purchases differ from premium sales; recheck before pricing.
- Console ports: certification, ratings and company registration costs are real and old numbers (a 2014 Xbox One port cost about $5,000) are dated.

## Related
- [[steam-launch-playbook]] — the Steam path in detail.
- [[web-game-portals]] — web/itch details.
- [[publishers-and-funding]] — when a publisher covers the platform you cannot.
- [[monetization-and-retention]] — Roblox purchases.
- [[game-dev-resources]] — engines and learning links.
- [[rbx-earning-and-devex]] — DevEx rates behind the Roblox row

## Sources (checked 2026-12-03)
- https://partner.steamgames.com/steamdirect
- https://www.gamedeveloper.com/business/valve-creates-new-rev-share-tiers-to-give-big-sellers-a-break
- https://itch.io/docs/creators/payments
- https://store.epicgames.com/distribution/revenue-programs/revenue-share (via search summary)
- https://developers.poki.com/guide
- https://create.roblox.com/docs/production/monetization/developer-exchange
- https://developer.apple.com/app-store/small-business-program/
- https://support.google.com/googleplay/android-developer/answer/112622
- https://developer.microsoft.com/games/publish (via search summary)
- https://www.notebookcheck.net/Indie-games-accounted-for-25-of-Steam-s-revenue-in-2025.1189429.0.html (via search summary)
- https://poki.com/blog/state-of-web-gaming-report-2026
