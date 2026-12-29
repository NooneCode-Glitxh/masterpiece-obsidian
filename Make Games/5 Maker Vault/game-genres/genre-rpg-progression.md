---
description: 'RPG and progression-driven games: why leveling and loot are fun, power-curve debates (Diablo), pacing and unlock math, and a small solo scope. Read before designing perks, levels, loot or a skill tree, including perks on top of another game.'
tags: [game-genres]
updated: 2026-12-03
---
# RPG and progression

Tags: **[src]** read, **[snip]** search snippet only, **[rule]** my judgment.

## How-to / examples

**Fantasy.** You become stronger and more yourself: a build you chose, gear you earned, a story you shaped.

**Loop**
- Second: act in combat or an event; see damage and a reward.
- Minute: finish an encounter, loot, spend a point.
- Session: a quest or dungeon, a level-up, a new ability.
- Long run: a build identity and an endgame.

**Fun levers**
- The Fight, Loot, Level cycle: for loot to motivate, power must trend upward over time [snip: Game Developer ARPG loot article].
- Power from several sources, not only items: Blizzard's David Kim described mixing character level, skill ranks and talents for Diablo IV and said power need not rise linearly [snip: Blizzard design post].
- Visible choice: perks and trees that change how you play, not just +2% [rule]. Sidegrades add depth without only raising numbers [snip: Game-Wisdom via Game Developer].
- Critics argue itemization that makes gear the only route to endgame power can feel frustrating [snip: Icy Veins coverage]; others defend power creep as a source of fresh items [snip].
- An ever-ending power curve is standard but a finite one removes a major allure of ARPGs [snip: Diablo 3 endgame article].

**Pacing / math.** Pick a target time per level-up (fast early, slower later, e.g. first levels in minutes) [rule]. Gate the next tier of content by power, but allow skilled players to skip ahead. Treat drop rates as probability: [[math-probability-and-expected-value]]; use pity or bad-luck protection to avoid long dry streaks [rule]. Review with the balance-review skill for faucets and sinks.

**Onboarding.** A first reward in 2 minutes; the first choice is simple (two options); avoid showing the whole tree. See [[game-onboarding-and-accessibility]]. Stat comparison with a delta on hover [rule, [[game-ui-by-genre]]].

**Hits vs flops (evidence)**
- Genre hit-rate data for RPG was not in the sources I read; treat as unknown [unverified].
- Pattern in the sources: loot-driven games succeed or fail on whether the next upgrade feels meaningful; complaints about Diablo IV itemization illustrate the flop side [snip].
- Roguelike progression is the dominant modern solo-friendly form (see [[genre-deckbuilder-card-roguelike]]).

**Audience / discovery.** Broad; Quantic Foundry's Power, Completion, Fantasy, Story and Challenge motivations map here [rule; [[player-motivation-sdt-and-play-styles]]]. Steam tags (RPG is huge and crowded), streamers, and wikis/guides sustain it [rule].

**Monetization.** Premium plus DLC; mobile RPGs often use gacha, which falls under paid random items rules: see [[genre-casino-gambling-themed]]. Do not assume F2P.

**Solo-dev scope.** Heavy if story-driven (content writing); light if the "RPG" is a stat layer on another loop (perks on a casino game, upgrades in a roguelike). Perk systems are the scope-friendly use. Content volume (items, quests) is the real cost.

**Minimum fun prototype.** One fight type, 10 perks of which a player picks 1 of 3 each level, 5 levels. Pass: testers argue about which perk is best and one of them says they want to try a different build.

**Notable examples (own words).** Diablo-style ARPGs: loot and builds. Stardew-style hybrids with RPG skills [[genre-cozy-farming-life-sim]]. Roguelike perks as the minimal RPG form.

## Gotchas
- Numbers that grow without meaning: +5% does not feel like progress.
- Power creep breaks old content; plan scaling.
- Dry streaks kill motivation; and "pity" systems touch gambling rules if paid.
- Do not claim RPG market data; none gathered.

## Related
- [[game-feel]] — level-up and loot feedback
- [[math-probability-and-expected-value]] — drop odds
- [[genre-deckbuilder-card-roguelike]] — run-based progression
- [[game-ui-by-genre]] — bars, hotbar and inventory HUD for RPGs
- [[gl-inventory-and-storage-design]] — loot, equip slots and stacking
- [[gl-activities-design]] — quests and side activities
- [[gl-economy-design]] — gold faucets, sinks and pricing curves

## Sources
- Game Developer, ARPG loot and Diablo 3 endgame (snippets): https://www.gamedeveloper.com/design/defining-loot-tables-in-arpg-game-design , https://www.gamedeveloper.com/design/the-endless-ending-of-diablo-3
- Blizzard, System Design in Diablo IV: https://news.blizzard.com/en-us/article/23232022/system-design-in-diablo-iv-part-i (snippet)
- Icy Veins on Diablo IV itemization: https://www.icy-veins.com/d4/news/is-diablo-ivs-itemization-killing-progression/ (snippet)
- Quantic Foundry: https://quanticfoundry.com/ (checked 2026-12-03)
