---
description: 'What six solo or near-solo breakout hits (Stardew Valley, Vampire Survivors, Balatro, Lethal Company, Undertale, Papers Please) teach: team size, dev time, what worked, published sales with year, and the lesson for a solo dev. Read before scoping a solo game or guessing what a hit looks like from the inside.'
tags: [game-postmortems, solo, indie, steam, lessons]
updated: 2026-12-03
---
# Solo breakout hits

Tags used: [src] official or developer page, [secondary] press report, [est] third-party estimate (tool named), [snip] search snippet only.

## How-to / examples

| Game | Who and how long | What worked | Published numbers |
|---|---|---|---|
| Stardew Valley | One person (ConcernedApe), 4 years solo, taught himself music, art, code and design [src: stardewvalley.net press page] | Calm farming loop, relentless polish, years of free updates | Over 30M by Feb 2024; over 41M by Dec 2024, about 26M on PC and 7.9M on Switch [src press page, via GamesRadar] |
| Vampire Survivors | One person (Luca Galante, "poncle") started 2020 in Phaser while unemployed; hired freelancers March 2022; moved engine mid-2022 [secondary] | One-input game, screen full of effects, cheap price, YouTubers | Over 27M players reported by poncle (GamesRadar) [secondary] |
| Balatro | One person (LocalThunk); timeline diary runs Dec 2021 to Feb 2024 release [secondary: PC Gamer] | Poker plus roguelike, huge score juice, Playstack publishing | 50,000 copies in hours (over $600,000), 250,000 in 3 days, 500,000 in 10 days, 5M later [secondary: Game Developer, PC Gamer, Shacknews] |
| Lethal Company | One person (Zeekerss, then 21); released 23 Oct 2023; his 20th game [secondary: Push to Talk] | Co-op, funny deaths, streamers retelling stories | No official figure. About 10M copies and $100M+ [est: Boxleiter method, Push to Talk]; 10.2M [est: VG Insights]; 12.5M [est: Gamalytic] |
| Undertale | One person (Toby Fox). Kickstarter started 24 June 2013, goal $5,000, ended at $51,125 [secondary: wiki] | Strong voice, music, choices that change the story | Sales not checked |
| Papers, Please | One person (Lucas Pope) with some help; planned 6 months, took longer; a fan wiki says about 9 months in 2012-2013 [secondary] | A tiny mechanic (inspect documents) turned into drama | Won the IGF grand prize and two other categories [secondary]; sales not checked |

## Details worth keeping

**Balatro.** LocalThunk said he expected a handful of sales and a return to his IT job (GamesRadar headline) [snip]. Playstack found it because someone checked every new Steam release daily, and saw it the day the page went up (PC Gamer headline) [snip]. Playstack called it the fastest-selling game in its eight-year history [secondary]. He later talked about heavy crunch and the toll on his health (GamesRadar headline) [snip]. See [[genre-deckbuilder-card-roguelike]] for the design side.

**Lethal Company.** Zeekerss put out 12 Roblox games from 2012 to 2016, moved to Unity in 2019, then shipped It Steals (2020), Dead Seater (2021), The Upturned (2022) before this one [secondary: Push to Talk]. He ran a Patreon from May 2022 with weekly dev journals. Playtests started 4 Aug 2023. Steam peak concurrent: about 611 on launch day, about 3,200 one week in, then about 12,220 and about 43,268 over the next two Mondays [secondary]. The jump came from streamers sharing funny moments. Nothing in the sources gives a total dev time; the Patreon log suggests about 17 months [est, my math from the Push to Talk dates].

**Vampire Survivors.** Galante has said his success was lucky and that cheap mobile clones flooded in (GamesRadar headline) [snip]. Price was low at the start [secondary]. Detail in [[genre-roguelike]].

**Stardew Valley.** The press page shows a long tail: roughly 10M more copies in the 10 months after Feb 2024 [src, my subtraction]. A solo game can keep selling for years if the dev keeps updating.

**Papers, Please.** Pope's own account (Vice interview): the six-month plan slipped when he took time for an iPad port and added team members [secondary]. The estimate was off, and the game still won.

## Lessons for a solo dev

- Years of small finished games came before almost every hit here (Zeekerss 19 earlier titles, Pope and Fox earlier work not checked). Ship small things first. See [[finishing-solo-projects]].
- A solo hit is rarely fast. Four years (Stardew), about two years (Balatro), about 17 months logged (Lethal Company).
- The game must be explainable in one line and look good in a 15-second clip.
- Update the game after launch. Stardew and Lethal Company both did.
- Roblox experience carries over: Zeekerss started there.

## Gotchas

- Sales numbers from Steam trackers are estimates and can differ by 20%+ (10.2M vs 12.5M above). Say which tool.
- Press often repeats the dev's first guess. Dev-time figures here come from interviews, not audits.
- Survivorship: hundreds of solo games with the same effort sold little. See [[gpm-failures-and-lessons]].

## Related
- [[gpm-patterns]] — the cross-game patterns these six feed
- [[gpm-failures-and-lessons]] — the other side of the same bet
- [[genre-roguelike]] — design detail for Vampire Survivors
- [[genre-deckbuilder-card-roguelike]] — Balatro design detail
- [[genre-cozy-farming-life-sim]] — Stardew Valley genre note
- [[finishing-solo-projects]] — how to actually finish
- [[cw-indie-gamedev]] — what r/gamedev post-mortems agree on
- [[steam-launch-playbook]] — launch steps

## Sources
- https://www.gamesradar.com/games/simulation/cozy-farming-sim-stardew-valley-has-sold-over-41-million-copies-as-of-right-now-with-over-half-on-pc-and-almost-8-million-on-the-switch — Stardew sales and platform split, checked 2026-12-03
- https://www.pushtotalk.gg/p/how-lethal-company-sold-10-million-copies — Zeekerss history, CCU growth, sales estimate method, checked 2026-12-03
- https://gamedeveloper.com/business/lethal-company-sold-an-estimated-10-million-copies — 10M estimate, search snippet, checked 2026-12-03
- https://www.pcgamer.com/games/card-games/the-official-balatro-timeline-documents-the-history-of-2024s-biggest-game-as-its-developer-went-from-obsessed-with-making-it-to-shocked-at-the-reception — Balatro timeline headline only (body not retrievable), checked 2026-12-03
- https://www.windowscentral.com/gaming/the-numbers-on-that-page-made-no-sense-balatro-developer-recalls-his-amazement-at-selling-50-000-copies-of-his-game-which-went-on-to-sell-5-million — Balatro launch numbers, snippet, checked 2026-12-03
- https://www.gamesradar.com/games/roguelike/vampire-survivors-developer-working-on-15-projects-not-15-games-after-the-hit-roguelike-reached-27-million-players-and-spawned-a-whole-subgenre/ — 27M players, snippet, checked 2026-12-03
- https://undertale.wiki/w/Kickstarter — Kickstarter dates and total, snippet, checked 2026-12-03
- https://www.vice.com/en/article/the-creator-of-papers-please-is-working-on-a-new-detective-game/ — Pope on schedule slip, snippet, checked 2026-12-03
