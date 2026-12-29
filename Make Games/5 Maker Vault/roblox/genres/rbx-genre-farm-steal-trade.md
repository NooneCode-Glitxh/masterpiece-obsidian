---
description: 'Grow a Garden and Steal a Brainrot style games: timers, stock rotations, mutations, steal and trade layers, how a 16-year-old prototype hit 22M concurrent, the fast fade afterward, ethics, minimum prototype and mass-production notes. Read before cloning or riding a viral loop.'
tags: [roblox, genre]
updated: 2026-12-03
---
# Genre: farm / steal / trade (the viral idle-collection wave)

Tags: **[src]** page read; **[snip]** search snippet / secondary only; **[vendor]** fan/stat/marketing site; **[rule]** my judgment. Chart numbers are third-party snapshots (see roblox/genres/_index.md).

## How-to / examples

**What it is.** Low-effort, timer-driven collection games that exploded in 2025: plant/own things that grow or earn while you are away, check a rotating shop, hatch pets, trade, and in some titles steal from other players.

**Core loop.** Second: plant/place and collect. Minute: check the shop stock, buy, place, react to an event. Session: chase a rare item or mutation, then log off and return to see growth. Grow a Garden's key retention hook per its operator: the garden keeps growing offline, so players return to new fruit **[src: GamesBeat interview]**.

**The fantasy.** Cozy ownership plus the lottery of rare finds, and for steal titles, social mischief.

**What makes it fun.**
- Always something ready: short timers (guides describe a seed shop restocking roughly every five minutes in the sequel **[snip]**) mean a check-in is rewarded.
- Server-wide events (weather) that change value; weather can add mutations like Wet or Shocked and rarer ones multiply crop value **[snip, fan guides, sequel-heavy]**.
- A visible flex: rare fruits and pets are shown to friends **[snip: Roblox listing]**.
- Steal layer: Kotaku (via summary) argues the real fun is stealing from and annoying other players; clips of losses explain the game to outsiders **[snip]**.

**Session length and first 5 minutes.** Short sessions and many returns **[rule]**. First 5 minutes: free starter seed or item, first harvest in under a minute, first shop visit, first sell.

**Social hooks.** Showing rare items, trading, gifting, server events everyone sees, stealing/defending, Discord stock trackers.

**Progression/meta.** Currency, plots, rebirth multipliers, pets, mutations, collections, leaderboards.

**Monetization norms.** Robux for stock restocks, seeds/eggs, speed boosts, extra slots; the game can be played free **[snip]**. Commentators call the pay-to-grow/steal-from-others structure somewhat exploitative: a former Square Enix exec said so of recent hits (quote summarized from GamesRadar snippet) **[snip]**. Paid random items need odds and PolicyService, see [[monetization-and-retention]].

**Update cadence.** Weekly: Splitting Point ships weekly updates for Grow a Garden **[src]**. Events are the content.

**How Grow a Garden grew (operator-stated, self-reported).**
- Made in a few days by an anonymous 16-year-old; launched March 26, 2025 **[src]**.
- When Splitting Point partnered, it had roughly 500 CCU and 10-20K DAU; about two weeks later around 100K CCU; a million CCU in about a month; peak 22.3M CCU, ~60M DAU peak, ~30B plays in 3-4 months (all per Jandel Madsen) **[src]**. Won Best New Experience at the Innovation Awards **[src]**.
- Lesson: a simple loop with a strong theme found an audience, then a team amplified it with weekly content. The prototype did not do it alone.

**Steal a Brainrot** (Do Big): loop is buy brainrot characters that earn income, steal others', rebirth; peak concurrent reported 25.4M-25.8M **[snip, conflicting]**. Won Best Innovation in a Branded Game 2026 (GOAT, Sony Pictures) **[src: newsroom]**.

**Where they are now.** On the 2026-12-03 snapshots, Steal a Brainrot is #19-21 (about 57-59K), and Grow a Garden did not appear in the top 40 **[vendor charts]**. A newer steal/collect title ("Steal An Egg and Collect Rare Pets") is #1 at roughly 677-734K, with "Snipe For Animals" and "Throw Food For Animals" at #9-12; I did not read them, so their loops are unverified **[vendor charts]**. Pattern: viral loop with a fresh theme replaces the last one in months.

**Scope for a solo dev.** Low-medium to build; marketing/theme timing is the hard part.

**Minimum fun version.** One plot, 4 plant types with timers, a shop with 5-minute stock, sell for coins, one weather event with a multiplier, save. Pass: a stranger returns after 30 minutes to something ready.

## Mass-production
- **Template-ability: very high.** Plot/slots, growth timers using timestamps, shop-stock rotator (server-wide RNG), event scheduler, mutation roller, trade, pet system. Reskin the theme (food, animals, tools) **[rule]**.
- **Quality floor:** timers use server time and survive offline; trading has no dupes (use transactional trade in [[data-and-saving]]); restock/events fire on schedule; odds shown; no scam-friendly design. If trading is possible, one dupe bug wrecks the economy **[rule]**.
- **Fast build, solo, with a kit:** 1-2 weeks to a themed clone core; events add more **[rule, estimate]**.
- **Trend-driven:** extremely. The window to ride a theme is weeks; clones followed Fisch in two weeks (see [[rbx-genre-fishing-rng-idle]]). Roblox leadership says it is shifting toward evergreen games (per a GamesRadar headline summary) and its algorithm now scores 28-day retention **[snip/src]**, so thin clones fade.

## Gotchas
- Server events need a server scheduler; client-timed events desync.
- The steal layer needs protection (offline lock, shield timers) or players quit after losses **[rule]**.
- Copying a hit's art/names risks takedown; the mechanic is not protected, the assets are (see [[rbx-genre-picking-for-volume]]).
- Pay-to-steal designs draw criticism; keep fairness, especially toward minors.
- A viral CCU number is not retention. Track D1/D7/D28 **[src]**.

## Related
- [[rbx-genre-tycoon]] — parent loop
- [[rbx-genre-simulator-collect]] — pets and eggs
- [[rbx-genre-fishing-rng-idle]] — luck variant
- [[monetization-and-retention]] — odds and receipts
- [[data-and-saving]] — trade transactions
- [[genre-cozy-farming-life-sim]] — the farming fantasy Grow a Garden borrows
- [[gl-inventory-and-storage-design]] — item instances and trading design

## Sources
- GamesBeat, Jandel interview: https://gamesbeat.com/janzen-madsen-interview/ (read)
- Roblox Tech Talks ep. 29 listing: https://about.roblox.com/newsroom/2025/09/roblox-tech-talks-episode-29-creator (read; no numbers)
- Roblox newsroom, Innovation Awards 2026: https://about.roblox.com/newsroom/2026/09/2026-roblox-innovation-awards (read)
- Roblox newsroom, discovery 2026-06: https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox (read)
- Steal a Brainrot summaries (Kotaku, Medium, PC Gamer): search 2026-12-03 (snippets; PC Gamer page body not retrievable)
- GamesRadar on monetization criticism and Roblox evergreen shift: search 2026-12-03 (snippet/headline only)
- Snapshots: https://endgametools.com/en/roblox/charts and https://statroblox.com/leaderboards/playing (read, 2026-12-03)
