---
description: 'Fishing, RNG-roll and idle-grind games on Roblox (Fisch, Fish It, Sol''s RNG): loop, luck stats, mutations, expected-value economy math from Roblox docs, clone speed, a solo-dev story, minimum prototype and mass-production notes. Read before building any roll-for-rare or incremental game.'
tags: [roblox, genre]
updated: 2026-12-03
---
# Genre: fishing / RNG / idle-incremental

Tags: **[src]** page read; **[snip]** search snippet / secondary only; **[vendor]** fan/stat/marketing site; **[rule]** my judgment. Chart numbers are third-party snapshots (see roblox/genres/_index.md).

## How-to / examples

**What it is.** A grind loop where the game rolls for rarity and you buy luck: cast, catch, sell, upgrade gear, go somewhere rarer. Sol's RNG is the pure form (roll for auras, craft luck gear, biomes change what appears) **[snip: guides]**.

**Core loop.** Second: cast/roll and see a result. Minute: sell, buy a better rod/potion. Session: a new island/biome, a rare catch, an event. Meta: collection and stat maximizing; Fisch has several end goals (collect fish, max stats, compete) **[src: DevForum spotlight]**.

**The fantasy.** "My next cast could be the one." Anticipation plus calm pace.

**What makes it fun.**
- Skill in a grind: Fisch uses a catch-bar minigame inspired by Stardew Valley, with a per-fish Resilience stat tuning difficulty and rods with special abilities **[src]**. Fish It later gained traction with simpler, near-automatic fishing **[snip]**: pick active skill or low-effort idle for your audience.
- Procedural variety: each Fisch fish has about 25 possible mutations driven by weight as a seed (hue, tint, sparkle) **[src]**.
- Environmental modifiers: Sol's RNG biome/weather/time-of-day affect which auras appear **[snip]**.
- Extreme rarity as a story: a fan guide cites one aura at 1 in 3 billion **[snip, unverified]**.

**Session length and first 5 minutes.** Cast within 10 s; first rare-ish catch within 2 minutes; first upgrade within 3 **[rule]**.

**Social hooks.** Show-off of rare catches, global announcements for rare rolls, trading, shared events and leaderboards **[rule]**.

**Progression/meta.** Rods/gear with stats and luck, enchants, quests, zones, collections.

**Monetization norms.** Luck boosters, auto-roll/auto-fish, extra slots, exclusive rods, event starter packs. Paid luck or paid rolls are paid random items: show odds with boosters' numeric effect, live odds update **[src: via [[monetization-and-retention]]]**. Ownership changes can hurt trust: Fisch was acquired by Do Big on Nov 2, 2024 and players were unhappy with later monetization per a snippet **[snip]**.

**Update cadence.** Fisch's solo dev prioritized quality over frequency and used events (a Halloween event put it on the front page with about 470K peak) **[src]**; Sol's RNG-style titles update frequently **[snip]**.

**Economy math you can copy (Roblox docs).** The Balance virtual economies doc models fishing: Catfish 70% at 10 gold, Trout 20% at 20, Salmon 10% at 30; EV per attempt 14 gold; 1,000 attempts a day is about 14,000 gold. A 24-hour Golden Salmon event (0.1% chance, 1,000 gold) raised faucets with no sink, gold piled up, and revenue fell afterward. Fix: event currency spendable only in an event shop **[src]**.

**Top examples (own words).**
- **Fisch** (WoozyNate, solo): about four months to build, scripts/models/builds by one person **[src]**; about 74-77K on 2026-12-03 (#14-16) **[vendor charts]**.
- **Fish It!**: launched about two weeks after Fisch and openly cites it as inspiration **[snip]**; about 77K (#15) on the same snapshot; peak claims conflict (270K vs 2.7M) so none is trusted **[snip, unreconciled]**. Lesson: fast simplified clones can build a larger audience than the original.
- **Sol's RNG x Ado**: about 58-59K (#18-21) **[vendor charts]**.

**Scope for a solo dev.** Low-medium. The proof is Fisch: one dev, four months. A simple roll loop is a week or two; depth is content.

**Minimum fun version.** One zone, 12 catches in 4 rarities, a sell button, 5 rods, a luck stat and one mutation roll, one timed event. Check: do testers say "again" after seeing a rare drop?

## Mass-production
- **Template-ability: very high.** Weighted-table roller, inventory, sell, gear stat modifiers, zone/biome modifiers, mutation generator, global announcements, event scheduler **[rule]**.
- **Quality floor:** rolls happen on the server, are never lost to a crash (grant item before showing it), odds are honest, no duplicate drops, no soft-lock from full inventory. If players cannot trust the roll, the game is dead **[rule]**.
- **Fast build, solo, with a kit:** 1-2 weeks for a themed variant **[rule, estimate]**.
- **Trend-driven:** high. Fish It followed Fisch in about two weeks **[snip]**; themes (fish, aura, animals) are cheap to swap.

## Gotchas
- Server RNG only; exploiters spam rolls (rate-limit) **[rule]**, see [[networking-and-security]].
- Show real probabilities, not rounded to something misleading; follow Roblox's paid-random rules.
- Inflation: model EV before adding a currency faucet **[src]**.
- Do not let boosters stack silently to absurd luck; cap and display.
- Reward schedules here are gambling-adjacent; read [[reward-schedules-and-gambling-ethics]].

## Related
- [[rbx-genre-simulator-collect]] — same shell, more zones/pets
- [[rbx-genre-farm-steal-trade]] — timers and events
- [[monetization-and-retention]] — paid random item rules
- [[reward-schedules-and-gambling-ethics]] — design ethics
- [[data-and-saving]] — never lose a roll
- [[genre-idle-incremental]] — cost curves and prestige math behind the grind
- [[math-probability-and-expected-value]] — luck stats and expected value of each roll

## Sources
- Balance virtual economies: https://create.roblox.com/docs/production/game-design/balance-virtual-economies.md (read)
- DevForum, Fisch spotlight: https://devforum.roblox.com/t/creator-spotlight-woozynate-makes-a-splash-with-fisch/3269481 (read)
- Fisch vs Fish It coverage (Games.gg, GINX, Roblox Wiki): search 2026-12-03 (snippets)
- Sol's RNG guides (ProGameGuides, Beebom, Sportskeeda): search 2026-12-03 (snippets, fan guides)
- Snapshot: https://endgametools.com/en/roblox/charts (read, 2026-12-03 15:10 UTC)
