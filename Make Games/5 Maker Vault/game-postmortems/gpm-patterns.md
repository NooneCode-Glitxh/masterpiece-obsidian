---
description: 'Cross-cutting patterns from the post-mortem notes: the one-line hook, small scope and fast first build, marketing timing (demo, Early Access, Next Fest), streamer appeal, update cadence and pricing, each backed by two or more real games. Read before planning, scoping or launching any game.'
tags: [game-postmortems, patterns, launch, scope, marketing]
updated: 2026-12-03
---
# Patterns across the post-mortems

Each pattern lists the games that show it. Evidence tags as in the other gpm notes. Patterns are my reading of the cases (judgment), not a statistical result.

## How-to / examples

### 1. The hook fits in one line
- Peglin: "Peggle meets Slay the Spire" [src: Zukowski, see [[gpm-casino-and-gambling-mechanics-games]]].
- Balatro: poker plus roguelike. Luck be a Landlord: slot machine as your deck.
- 99 Nights in the Forest: survive N days, with a mascot deer [src: DevForum].
- Bramble Royale had none, per its own dev [src].
Test: say it in one breath, then see if a stranger wants to watch it.

### 2. Small scope, fast first playable
- Peak: month-long jam [secondary]. 99 Nights: week-long jam grew to about 3 months [src]. Inscryption: 48-hour jam seed [secondary]. Dicey Dungeons: Seven Day Roguelike jam [secondary].
- R.E.P.O.: "let's just fail quickly" after six years on the previous game [secondary].
- Counter-cases: Bramble Royale 4 years part-time, Concord long cycle [see [[gpm-failures-and-lessons]]]. Stardew's 4 years worked, but it was one person in a genre with a loyal audience.
- Rule: get a playable loop to strangers within weeks, not years.

### 3. Marketing timing
- Start before launch. Peglin: Steam page two years early, public demo, online festivals [src]. Slay the Spire: 14 months of Early Access [secondary]. Hades: about 2 years of Early Access [secondary].
- Balatro's publisher found it the day its Steam page opened [snip]. A publisher helps, but the page must exist.
- Launch day alone is weak. Slay the Spire sold about 800 copies in 3 days, then a streamer changed it [src]. Bramble Royale's wishlists stalled before Next Fest [src].
- No Early Access or demo cost Bramble Royale its wishlist runway, per its dev [src].
- Showcases work for niche puzzles: the dev of "What's the Password?" launched next to the Cerebral Puzzle Showcase and sent about 500 prerelease keys three weeks early [src: TrampolineTales blog].

### 4. Streamer and clip appeal
- Among Us: boom when big streamers played it in mid-2020 [snip].
- Lethal Company: streamers' funny moments, CCU from about 611 to about 43,268 in weeks [secondary].
- Slay the Spire: one Chinese streamer, China about 30% of sales [src]. Vampire Survivors: YouTubers [secondary]. Luck be a Landlord: hundreds of YouTube videos [src].
- Dress to Impress: TikTok pose and celebrity streams [tracker].
- Design for it: moments that are funny or surprising in 15 seconds, readable score numbers, easy co-op.

### 5. Update cadence
- Weekly: Slay the Spire patches [src], 99 Nights weekly with an "Update Party" [src], Grow a Garden weekly [src].
- Big scheduled events: Adopt Me (Pets, Ocean Egg), Blox Fruits (Dragon Rework to 2.77M CCU [tracker]).
- Years of support: Stardew (10M more copies in 2024 [src]), Dead Cells (10M by 2023 [secondary]).
- Counter: Peak's devs expect the graph to fall and plan for it [snip].

### 6. Price and value
- Low: Luck be a Landlord $4.99 [est: SteamSpy], R.E.P.O. $9.99 [secondary]. Peglin and deckbuilders $17.99-$19.99 [src: Zukowski].
- Cheap games spread more with groups and streamers. Premium games rely on reviews.
- No evidence in these cases that a discount alone saved a weak launch. See [[pricing-premium-games]].

### 7. Data beats guessing
- Slay the Spire: two devs, 90+ metrics, pick rate and win-deck rate [src].
- Peglin: demo playtime median 67 minutes was the proof [src].

### 8. The long road before the hit
- Zeekerss: 19 prior titles [secondary]. Terry Cavanagh and Daniel Mullins had earlier games [not checked in detail]. Semiwork: six-year Voidigo [secondary].
- Most "overnight" hits have a long list of earlier small games.

## Suggested decisions

- Roblox: jam a loop, test with real players in a week, ship weekly updates, aim a thumbnail at TikTok.
- A casino-style roguelike: write the one-line hook, put a demo on itch or Steam early, log which perks players pick.
- Mods and sites: the same rule applies to promo clips (see [[short-form-video]]).

## Gotchas

- A pattern with 2-4 supporting cases can still be survivorship bias. The failures note shows games that did the same things and flopped.
- Roblox numbers come from trackers that disagree. Treat as order of magnitude.
- Pricing evidence is thin here. Check [[game-metrics-that-matter]] and current Steam prices before choosing.

## Related
- [[gpm-solo-breakout-hits]] — Balatro, Lethal Company, Stardew, Vampire Survivors
- [[gpm-small-team-roguelikes-and-deckbuilders]] — Early Access and data
- [[gpm-casino-and-gambling-mechanics-games]] — hook and demo
- [[gpm-roblox-hits]] — cadence and virality on Roblox
- [[gpm-multiplayer-party-games]] — streamer and spike patterns
- [[gpm-failures-and-lessons]] — the counter-evidence
- [[steam-launch-playbook]] — launch steps
- [[scoping-and-mvp-triage]] — scope cuts
- [[community-to-customers]] — turning players into buyers
- [[rbx-live-ops-and-updates]] — Roblox cadence

## Sources
- All evidence is cited in the six other gpm notes; open them for URLs.
- https://howtomarketagame.com/2022/05/04/how-peglin-made-1049413-in-1-week/ — Peglin demo and wishlists, via vault note, checked 2026-12-03
- https://blog.trampolinetales.com/whats-the-password-is-now-profitable-budget-breakdown/ — showcase timing and key outreach, read 2026-12-03
