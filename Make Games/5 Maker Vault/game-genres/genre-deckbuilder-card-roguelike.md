---
description: 'Deckbuilder and card roguelikes (Slay the Spire, Balatro, Peglin): what makes them fun, balance by data, launch evidence and Steam numbers. Read before designing a card or run-based build game, including casino-flavored ones.'
tags: [game-genres]
updated: 2026-12-03
---
# Deckbuilder / card roguelike

Tags: **[src]** read on a page, **[snip]** search snippet only, **[rule]** my judgment.

## How-to / examples

**Fantasy.** You assemble an engine out of random offers and then watch it go off. Each run you are a different build; the "wow" is the combo you found.

**Loop**
- Second: play a card or hand, see the number.
- Minute: finish a fight or blind; pick 1 of ~3 rewards.
- Session: a full run of 30-60 minutes [rule]; die or win, unlock something, restart.

**Fun levers**
- Information first: Slay the Spire shows enemy intent with exact damage so randomness lives in your draw, not hidden enemy rolls [snip; see [[game-ui-by-genre]]].
- A run with no enemy to dodge: LocalThunk said Luck Be a Landlord was Balatro's biggest influence, loving a roguelike where you only chase a high score [snip, GamesRadar via search]. Solitaire was later named as debatably the most important inspiration [snip].
- Synergy discovery: players find "broken" combos; designers keep them possible. Slay the Spire's team cut a very large number of card ideas for Slay the Spire 2, calling it destructive [snip, PC Gamer headline].
- Score juice on the one moment that matters (Balatro stacks sound, tick-up, per-card pops) [src via [[game-ui-by-genre]] citing GMTK]. See [[game-feel]].
- Choice density: three rewards per step, a shop, skipping allowed [rule].

**Pacing / math.** Scores or damage need a target curve per stage: each blind or act should require roughly the output a decent build can hit with a good pick, not a fixed deck [rule]. Slay the Spire's team used playtester data every build: daily builds with changelog to a testers Slack, balance from what they observed [snip, GDC 2019 coverage]. For odds of drawing a card and expected value use [[math-probability-and-expected-value]].

**Onboarding.** Teach with the first fight or blind, small deck first, one new rule per encounter. Show a deck viewer early (Balatro added deck view after testers counted cards by hand [src via game-ui-by-genre]).

**Hits vs flops (evidence)**
- Zukowski 2022: roguelike deckbuilders were the best indie genre by median sales, but only 99 such games were released 2019-2022 (VG Insights, AA/AAA and games under 10 reviews filtered out) [src, via Game World Observer].
- 2025: 11 of 212 roguelike deckbuilders reached 1,000 reviews, 5.1% [src]. The audience is hungry, the bar is high: derivative decks drown.
- Peglin: 80,204 units in week one at $17.99 per the article (gross $1,049,413 before Steam cut), 76,000 wishlists on launch day, a replayable public demo with median playtime 67 minutes (survey median 25), many festival entries, streamers; social media and press did little [src, Zukowski]. Treat the numbers as one case, not a promise.
- Balatro: side project started 2021, first 18 months "making it high enough quality for myself", sold 50,000 copies in the first hours on Steam and passed 500,000 in 10 days per press summaries; headlines later say about 5 million [snip, mixed sources, unverified figures]. LocalThunk said he realized it was special when a friend had played 20 to 40 hours [snip].
- Slay the Spire: a weak first days in Early Access, then a Chinese streamer lifted sales; left EA 2019-01-23 and a Gamasutra headline states 1.5 million sold [snip].

**Audience / discovery.** Steam players who already know the genre; they do not wishlist unfamiliar gameplay (Zukowski) [snip]. Streamers and demos are the engine. Quantic Foundry's Strategy and Challenge motivations fit [rule].

**Monetization.** Premium price ($15-$20 range seen above) plus cosmetic or character DLC; no paid randomness. [rule] Sales figures above are all premium.

**Solo-dev scope.** Doable: Balatro was one dev. Cost is content (cards/jokers, 100+ items) and balance, not engine. Start with 15 cards and 3 enemies.

**Minimum fun prototype.** One character, 20 cards, 3 enemy types, one reward pick after each fight, 3 fights in a row. Pass test: the tester starts a second run unprompted and describes a combo they want. Skip meta-progression until then.

**Notable examples (own words).**
- Slay the Spire: fixed-intent enemies, branching map, start-of-run choices.
- Balatro: poker hands scored with joker modifiers; chase an escalating target.
- Peglin: pachinko-style orb shooting with relics, a deckbuilder with aim.
- Luck Be a Landlord: slot-machine symbols as the deck; the roguelike behind Balatro's biggest influence.

## Gotchas
- Cutting power is hard: Slay the Spire 2 developers said an early idea to reduce the card pool was hated by players [snip, PC Gamer].
- Gambling imagery has rating consequences: see [[genre-casino-gambling-themed]] (PEGI Balatro episode).
- Do not show a randomness the player cannot influence at all; decision matters [rule].

## Related
- [[game-ui-by-genre]] — card/roguelike UI patterns
- [[math-probability-and-expected-value]] — draw odds, EV
- [[genre-casino-gambling-themed]] — ratings and platform rules for poker or slot flavors
- [[gl-economy-design]] — shop prices and gold flow across a run
- [[game-onboarding-and-accessibility]] — teaching card rules without text walls

## Sources
- Zukowski genre data: https://gameworldobserver.com/2022/04/22/roguelike-deckbuilders-beat-all-indie-genres-on-steam-in-terms-of-sales-but-only-99-such-titles-released-since-2019 (checked 2026-12-03)
- Zukowski 2025: https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/ (checked 2026-12-03)
- Peglin launch: https://howtomarketagame.com/2022/05/04/how-peglin-made-1049413-in-1-week/ (checked 2026-12-03)
- Balatro interviews (search snippets): https://www.pcgamer.com/i-dont-play-poker-at-all-says-solo-developer-who-made-the-poker-roguelike-i-cant-stop-playing/ , https://www.gamesradar.com/games/roguelike/balatro-creator-initially-considered-a-steam-release-in-part-to-help-get-a-game-developer-job-somewhere-and-after-5-million-sales-id-say-he-found-one
- Slay the Spire GDC 2019: https://gdconf.com/news/learn-slay-spires-successful-metrics-driven-approach-game-balancing-gdc-2019 (snippet only)
- Gamasutra sales headline: https://gamasutra.com/business/after-a-worrisome-start-i-slay-the-spire-i-has-sold-more-than-1-5-million-copies (snippet only)
