---
description: 'Post-mortem facts on Slay the Spire, Hades, Dead Cells and Inscryption: team size, Early Access path, what worked, what stumbled, published sales with year, and what a solo dev can copy. Read before planning an Early Access run or a roguelike or deckbuilder.'
tags: [game-postmortems, roguelike, deckbuilder, early-access, small-team]
updated: 2026-12-03
---
# Small-team roguelikes and deckbuilders

Tags: [src] read on the page, [secondary] press, [snip] search snippet only.

## How-to / examples

### Slay the Spire (Mega Crit)
- **Team:** two full-time developers, Anthony Giovannetti and Casey Yano [src: Game Developer, Feb 2018].
- **Path:** Early Access 14 Nov 2017, 1.0 on 23 Jan 2019, weekly patches throughout [src, secondary].
- **Slow start:** about 800 copies in the first 3 days; keys sent to YouTubers and press mostly "went out into the void" [src: Game Developer, Mar 2019]. A Chinese streamer then lifted sales, and China became about 30% of sales [src].
- **Sales:** about 700,000 by April 2018 [secondary], 1.5M by March 2019 [src: Game Developer headline and text].
- **Balance by data:** a metrics server logged pick rate and win-deck appearance for every card from prototyping on. Three graphs grew to at least 90. One hour of live data beat all prototype data. A Discord bot collected tagged feedback [src: Game Developer, Feb 2018].
- **Example fix:** Dual Wield was rarely picked, got a buff that enabled infinite combos, then was limited to Skill cards [src].
- **Lesson:** two people balanced hundreds of cards by watching player choices, not by guessing.

### Hades (Supergiant)
- Early Access Dec 2018 (Epic Store exclusive at first), 1.0 on 17 Sep 2020 [secondary].
- Passed 1M copies in under two years; about 700,000 of those during Early Access [secondary: Supergiant tweet via press].
- Studio size is about 25 people (Wikipedia, 2024). That covers the whole studio, not the Hades team [secondary].
- Hades II was about twice the size and spent about half as long in Early Access (1 year 4 months), because the team knew what had to be in it [secondary: GamesRadar headline].
- Lesson: a long Early Access run funded and shaped the game. See [[genre-roguelike]].

### Dead Cells (Motion Twin, then Evil Empire)
- Motion Twin called it a "last chance project" for the studio [secondary: GDC 2019 coverage].
- Early Access May 2017; about 730,000 copies since the Early Access launch (Motion Twin's Steve Filby, via PCGamesInsider) [secondary]; over 1M by GDC 2019, about 60% on PC and Switch strongest on console [secondary]; over 10M by June 2023 [secondary].
- Evil Empire formed in 2018 in partnership with Motion Twin to make new content [secondary].
- Their later roguelike Windblown was called "too punishing" by its own team [secondary: PCGamesN headline].
- Lesson: Early Access was both the money and the design tool.

### Inscryption (Daniel Mullins)
- Began as a 48-hour Ludum Dare 43 jam game, "Sacrifices Must Be Made", put on itch.io Dec 2018 [secondary: Game Developer].
- Released 19 Oct 2021 on PC, publisher Devolver. 100,000 in 3 days, 250,000 in 9 days, over 1M in under 3 months [secondary: Devolver via press].
- Mullins gave a GDC 2022 post-mortem, "Sacrifices Were Made" [src: GDC Vault listing]. He used public-domain 3D art next to commissioned pieces, and ran an ARG whose last ending was mailed on a floppy disk [secondary].
- Lesson: a jam prototype with a strong twist can be the seed of a bigger game. The surprise layers (puzzle room, ARG) were the marketing.

## What to copy

1. Log what players pick, from the first build. A simple event log per run is enough.
2. Ship a rough Early Access or public demo only if weekly updates are affordable. Hades, Dead Cells and Slay the Spire all did weekly or frequent patches.
3. Keys to streamers did little for Slay the Spire until one streamer picked it up. Plan for a second wave, not one launch day.
4. Use a jam to find the twist, then expand (Inscryption, Dicey Dungeons in [[gpm-casino-and-gambling-mechanics-games]]).

## Gotchas

- Slay the Spire 2's developers said an early idea to shrink the card pool was hated by players [secondary: PC Gamer headline]. Cutting content is hard once players own it.
- Team size above is the credited core, not a full count of contractors or musicians. Not checked per game.
- Press figures differ slightly between outlets (Slay the Spire "500,000 players" in Feb 2018 by SteamSpy vs "700,000 copies" by April 2018). Use the date with the number.

## Related
- [[genre-roguelike]] — design levers and scope
- [[genre-deckbuilder-card-roguelike]] — card-game design and Steam numbers
- [[gpm-casino-and-gambling-mechanics-games]] — deckbuilders with gambling mechanics
- [[gpm-patterns]] — Early Access and update cadence across games
- [[game-metrics-that-matter]] — what to log
- [[steam-launch-playbook]] — Next Fest, wishlists, demo
- [[playtesting-for-indies]] — feedback loops

## Sources
- https://www.gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder — team of two, metrics, patches, read via fetch tool, checked 2026-12-03 (Feb 2018 article)
- https://gamedeveloper.com/business/after-a-worrisome-start-i-slay-the-spire-i-has-sold-more-than-1-5-million-copies — 800 copies, Chinese streamer, 1.5M, checked 2026-12-03
- https://www.pcgamer.com/uk/mythological-roguelike-hades-has-sold-more-than-1-million-copies/ — Hades 1M, search snippet, checked 2026-12-03
- https://www.gamesradar.com/games/hades/despite-being-twice-the-size-of-hades-hades-2-spent-half-as-long-in-steam-early-access-because-its-devs-already-knew-what-needed-to-be-in-it — Hades II Early Access length, headline snippet, checked 2026-12-03
- https://www.usgamer.net/articles/dead-cells-has-sold-over-one-million-units-mostly-on-pc-and-switch-gdc-2019 — Dead Cells 1M, snippet, checked 2026-12-03
- https://www.pcgamesinsider.biz/news/66984/dead-cells-has-sold-730k-copies-since-early-access-launch/ — 730k figure, snippet, checked 2026-12-03
- https://www.pcgamer.com/dead-cells-sells-over-10-million — 10M, snippet, checked 2026-12-03
- https://www.gamedeveloper.com/design/how-game-jam-sacrifices-became-inscryption — jam origin, snippet, checked 2026-12-03
- https://gamedeveloper.com/business/demonic-deck-builder-inscryption-passes-1-million-sales — Inscryption 1M, snippet, checked 2026-12-03
- https://gdcvault.com/play/1027609/Independent-Games-Summit-Sacrifices-Were — GDC 2022 talk listing, checked 2026-12-03
