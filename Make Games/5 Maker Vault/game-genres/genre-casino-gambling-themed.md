---
description: 'Casino and gambling-themed games: what makes them fun without real money, the ethics line, and what Roblox, Apple, Google, Steam, PEGI and ESRB say (including the Balatro PEGI 18 case). Read before shipping any slot, roulette, poker or card-gambling mechanic, especially on Roblox or mobile.'
tags: [game-genres]
updated: 2026-12-03
---
# Casino and gambling-themed games

Tags: **[src]** read on the page, **[snip]** search snippet only, **[rule]** my judgment. Not legal advice; recheck current policy before shipping.

## How-to / examples

**Fantasy.** Risk, nerve and the big swing: the dealer, the table, the near-miss, the lucky streak. Nobody needs real money for this; the tension comes from stakes inside the game (life, rent, sanity).

**Loop**
- Second: bet, pull, flip, see the result.
- Minute: a hand or round; decide how much to risk.
- Session: a run through a casino night or a series of rounds with a boss at the end.

**Fun levers**
- Make risk a decision, not a coin toss: Buckshot Roulette turns roulette into a turn-based duel with items and information [snip]. Balatro scores poker hands for a high number rather than money [see [[genre-deckbuilder-card-roguelike]]].
- Diegetic table and dealer; sound and slow reveals [src via [[game-ui-by-genre]] tabletop row].
- Pure luck should be small, skill/choice large: that keeps it a game and away from gambling mechanics [rule].
- For the psychology of variable rewards and near-misses see [[reward-schedules-and-gambling-ethics]]; math in [[math-probability-and-expected-value]].

**Pacing / math.** Show the odds you use. House edge in a slot-like mechanic is just EV: expected return per bet. If the in-game currency has no real-money exit, the "edge" is a pacing tool [rule].

**Onboarding.** Teach the rules of the table in one hand; show the payout table. Hidden math pushes players to spreadsheets [src via game-ui-by-genre].

### Platform and ratings rules (read before building)

- **Roblox paid random items:** any random outcome bought directly or indirectly with Robux or paid in-game currency (eggs, crates, wheels, luck boosts, spin tickets) needs all outcomes and real odds as percentages that total 100% shown before purchase; (i) icon alone is not enough; boosts must update displayed odds [src: Roblox Creator Docs]. Eligibility is per user via `PolicyService:GetPolicyInfoForPlayerAsync()` -> `ArePaidRandomItemsRestricted`; restricted users need a free path, a predetermined order, direct purchase at expected-value price, or the item hidden/blocked [src].
- **Roblox simulated gambling:** the docs page above does not cover it. Developer-forum posts and secondary reporting say Roblox banned playable simulated gambling in 2023 (90-day window to comply; one post says even in 17+ experiences), while gambling imagery or non-playable casinos are still allowed [snip, community and Techcrunch-level coverage; official announcement not read]. Treat "no playable casino games on Roblox for anyone" as the safe assumption until you read the current Roblox Community Standards yourself.
- **Apple App Store:** 3.1.1 loot boxes must disclose odds before purchase. 5.3.3 forbids buying credit for real-money gaming via in-app purchase. 5.3.4: real-money gaming needs licenses, geo-restriction, and must be free to download [src: Apple guidelines]. The retrieved text said nothing on simulated (play-money) casinos; check your age-rating answers (2.3.6) honestly [src].
- **Google Play:** the policy page I read lists "App must not provide simulated gambling content (social casino, virtual slot machines)" in an ad-requirements context, and says real-money gambling needs approved operators, licenses, free download, no Play Billing, and an AO/IARC adult rating [src, wording partly unclear: verify].
- **Steam:** Valve's Online Conduct update in 2023 made gambling on or through Steam a bannable offense, aimed at third-party gambling sites [snip]. I found no clear statement on fake-money casino games; the store carries a gambling tag [snip]. Ask Steamworks support if unsure.
- **ESRB/PEGI:** ESRB label "In-Game Purchases (Includes Random Items)", PEGI "Includes Paid Random Items"; these labels do not change age ratings themselves [snip]. PEGI says simulated casino or betting-hall gambling stays PEGI 18 [src: Game Developer].
- **Balatro case:** PEGI rated Balatro 18 in 2024 for gambling-like content, publisher appealed, and on 2025-02-24 it became PEGI 12 because of "mitigating fantastical elements"; Luck Be a Landlord was also moved to 12 for lacking transferable gambling skills; PEGI promised more granular criteria [src: Game Developer]. Early reports said some stores delisted it while the 18 stood [snip].

**Ethics (short).** Do not tie paid random rewards to gambling visuals for minors, do not pay out anything with real value, show odds, avoid dark patterns (streak pressure, loss disguised as win). Details in [[reward-schedules-and-gambling-ethics]].

**Hits vs flops.** Hits make gambling a *theme* over a skill-and-choice core: Buckshot Roulette passed 1 million Steam copies in just over a week from its April 2024 launch and was later reported near 8 million (one Statista-style estimate gives a much wider range; unverified) [snip]; Balatro as above. Flops: slot clones with no skill, hit by store rules and ratings [rule].

**Audience / discovery.** Steam horror and card communities, streamers (Buckshot's rise was streamer driven [snip, GamesRadar headline suggests visibility]), card-game fans. 17+ on Roblox is not a safe workaround [snip].

**Monetization.** Premium price. Avoid paid randomness. If F2P: no random paid outcomes without odds and restricted-user path [src].

**Solo-dev scope.** Small if tabletop-sized (one room, a few mechanics): a tabletop casino duel game is the typical example. Cost is polish and sound, not systems.

**Minimum fun prototype.** One table, one opponent, 3 items, one "bet" decision with visible odds, 5-minute duel. Test: tester narrates a plan before each turn.

**Notable examples (own words).** Buckshot Roulette: horror duel with a shotgun and items. Balatro: poker-scoring roguelike. Luck Be a Landlord: slot symbols as a roguelike. Social casino apps: virtual slots, the category platforms regulate.

## Gotchas
- Age rating can change store availability; plan for a rating appeal or a design change [src: Balatro].
- Do not use real payouts, ever, unless you are a licensed operator [src: Apple 5.3.4, Google].
- "Fake money" Robux sinks are paid random items: odds disclosure applies [src].
- Platform policy moves; this note was checked 2026-12-03 and some official pages were unreachable (Roblox help 403).

## Related
- [[reward-schedules-and-gambling-ethics]] — psychology and ethics depth
- [[math-probability-and-expected-value]] — odds and EV
- [[monetization-and-retention]] — Roblox shop and retention
- [[game-ui-by-genre]] — tabletop/casino HUD row where the board is the UI
- [[gl-economy-design]] — chip currency, faucets and sinks

## Sources
- Roblox paid random items: https://create.roblox.com/docs/en-us/production/monetization/paid-random-items (checked 2026-12-03)
- Roblox simulated gambling (secondary): https://devforum.roblox.com/t/clarity-around-playableunplayable-gambling-in-17-experiences/3097203 , https://techcrunch.com/2023/08/18/roblox-children-gambling-class-action-lawsuit-robux/ (snippets only)
- Apple guidelines: https://developer.apple.com/app-store/review/guidelines/ (checked 2026-12-03)
- Google Play: https://support.google.com/googleplay/android-developer/answer/9877032 (checked 2026-12-03)
- Steam: https://sg.news.yahoo.com/valve-updates-steam-code-conduct-164000207.html (snippet only)
- PEGI/ESRB labels: https://www.fieldfisher.com/en/services/technology-outsourcing-and-privacy/technology-and-outsourcing-blog/european-ratings-board-introduces-paid-random-item , https://perkinscoie.com/insights/blog/esrb-issues-labeling-requirement-video-games-containing-loot-boxes (snippets)
- Balatro PEGI: https://www.gamedeveloper.com/business/balatro-s-contentious-pegi-18-rating-has-been-amended-thanks-to-mitigating-fantastical-elements- (checked 2026-12-03)
- Buckshot sales: https://gamedeveloper.com/press-release/viral-horror-hit-buckshot-roulette-crosses-1-million-copies-sold-on-steam (snippet)
