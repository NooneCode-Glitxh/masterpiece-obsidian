---
description: 'Balatro, Luck be a Landlord, Peglin, Dicey Dungeons and the 2025 deckbuilder crowding (Bramble Royale) as case studies for casino-flavored roguelikes: team, dev time, what hooked players, published numbers, and what it means for a casino-style game. Read before designing perks, odds or a score loop.'
tags: [game-postmortems, casino, gambling, roguelike, deckbuilder]
updated: 2026-12-03
---
# Casino and gambling mechanics games

Tags: [src] read, [secondary] press, [est] estimate with tool, [snip] search snippet only.

## How-to / examples

| Game | Team and time | The hook | Numbers |
|---|---|---|---|
| Luck be a Landlord | One person, Dan DiIorio (TrampolineTales) | Slot-machine symbols are your deck; rent is due; chase a score | $4.99 on Steam; 200,000-500,000 owners [est: SteamSpy range]. He says hundreds of YouTube videos made it a financial success [src: his blog] |
| Balatro | One person, Dec 2021 to Feb 2024 [secondary] | Poker hands scored by joker modifiers | 5M later; details in [[gpm-solo-breakout-hits]] |
| Peglin | Small team, Steam page two years before launch | Pachinko-style orb shooting plus relics | 80,204 units week one, 76,000 wishlists launch day, public demo median playtime 67 min [src: Zukowski, 2022] |
| Dicey Dungeons | Terry Cavanagh (design), Justo Delgado Baudi (code), Marlowe Dobbe (art), Chipzel (music) | Dice as your resources, characters change the rules | Released 13 Aug 2019; first month outsold his previous two Steam games combined, no units given [secondary: GamingOnLinux] |
| Bramble Royale (counter-case) | Eric Farraro, about 4 years part-time | Card deckbuilder with a 3-hero team | Launched 26 Mar 2025: 621 units and about $7,100 gross in week one, peak 35 concurrent [src: dev's own retro] |

## What each one teaches

**Luck be a Landlord.** Balatro's creator said it was his biggest influence [snip: GamesRadar via search]. The pattern: a gambling machine you can see through and bend, with no enemy, only a number to beat. Dan also said sales came late and that it never dipped under 100 concurrent players after endless mode was added [secondary]. The loop itself carried the game.

**Balatro.** The same idea with better feel: score numbers climb, sounds stack, every joker changes the math. The gambling look cost it a PEGI 18 rating (see [[genre-casino-gambling-themed]]).

**Peglin.** Zukowski's breakdown shows the demo as the engine: wishlists from a public demo, online festivals, a clear one-line pitch (Peggle meets Slay the Spire). Social media and press did little [src].

**Dicey Dungeons.** Started as a Seven Day Roguelike jam prototype in 2018, then about three months of work before the first public build [secondary]. Dobbe said the team chose more enemies with more mechanics over fewer enemies with more animation [secondary]. Cavanagh's design shows how to mix chance and control: you roll dice, but you choose where each die goes. See [[gl-economy-design]] for odds and payout math.

**Bramble Royale.** The dev blames deckbuilder fatigue in 2025, no hook you can see at a glance, a 4-year cycle that wore down brand momentum, and no Early Access [src]. A deckbuilder was the best indie genre in 2019-2022 [src: Zukowski], and 5.1% of roguelike deckbuilders reached 1,000 reviews in 2025 (11 of 212) [src, from [[genre-deckbuilder-card-roguelike]]]. The genre pays only if the hook is clear.

## For a casino-style game

- Give each perk a visible effect on the score or odds, like jokers and symbols. Players should be able to say "this does X" in one line.
- Keep randomness you can influence: choose placement (Dicey Dungeons), choose which cards to keep (Balatro).
- Show juice on the one big moment: score tick-up, stacked sound, pop per item.
- Make a one-line hook before building more content. The test: could a streamer say it in one breath?
- Ship a short public demo early. Peglin and Bramble Royale both show the demo is where wishlists come from.
- Gambling look has rating and store consequences, especially on Roblox and mobile: [[genre-casino-gambling-themed]], [[reward-schedules-and-gambling-ethics]].

## Gotchas

- SteamSpy ranges are wide (200,000-500,000 here). Do not quote a midpoint as a fact.
- Luck be a Landlord's and Balatro's success says nothing about copycats. Bramble Royale shipped into a crowded year.
- Balatro and Landlord are score-chase games with no real money. Real-money-looking odds are a different problem.

## Related
- [[genre-casino-gambling-themed]] — ratings and platform rules
- [[genre-deckbuilder-card-roguelike]] — deckbuilder design and Steam data
- [[reward-schedules-and-gambling-ethics]] — odds, pity, ethics
- [[gl-economy-design]] — payouts and sinks
- [[gpm-solo-breakout-hits]] — Balatro in more detail
- [[gpm-failures-and-lessons]] — Bramble Royale and others
- [[gpm-patterns]] — hook and demo patterns

## Sources
- https://blog.trampolinetales.com/whats-the-password-is-now-profitable-budget-breakdown/ — YouTube credited for Landlord, dev's other game's budget, read 2026-12-03
- https://www.steamspy.com/dev/TrampolineTales — owner range, snippet, checked 2026-12-03
- https://howtomarketagame.com/2022/05/04/how-peglin-made-1049413-in-1-week/ — Peglin numbers, read in an earlier vault note, checked 2026-12-03
- https://www.gamingonlinux.com/2019/11/dicey-dungeons-outsold-terry-cavanaghs-last-two-steam-games-in-the-first-month — Dicey Dungeons first month, snippet, checked 2026-12-03
- https://www.gamedeveloper.com/disciplines/road-to-the-igf-cavanagh-houston-dobbe-s-i-dicey-dungeons-i- — team roles, snippet, checked 2026-12-03
- https://slothwerks.substack.com/p/bramble-royale-steam-launch-retro — Bramble Royale retro, read 2026-12-03
- https://www.gamesradar.com/games/roguelike/balatro-creator-initially-considered-a-steam-release-in-part-to-help-get-a-game-developer-job-somewhere-and-after-5-million-sales-id-say-he-found-one — Landlord as Balatro influence, snippet, checked 2026-12-03
