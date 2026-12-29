---
description: 'Soulslikes and action RPGs: stamina combat, bosses, death-as-teaching, Miyazaki on difficulty, Steam saturation numbers, and a brutally honest solo scope. Read before building a Souls-style or boss-fight action RPG.'
tags: [game-genres]
updated: 2026-12-03
---
# Genre: soulslike / action RPG

Tags: **[src]** = page I fetched; **[snip]** = search summary only; **[rule]** = my judgment, unsourced.

## How-to / examples

### Fantasy and loop
- Fantasy: a small fragile person in a huge hostile world who becomes capable through learning.
- Second: attack, dodge, stamina check. Minute: one enemy encounter read, bait, punish. Session: a path between checkpoints, ending on a boss; death returns you to a checkpoint and you try again **[rule]**.
- Core structure: bonfire/checkpoint, enemies respawn, currency lost on death and recoverable once, build via stats/weapons, bosses as milestones.

### What makes it fun (levers)
- **Achievement through difficulty.** Miyazaki said Dark Souls' concepts were achievement and discovery, with high difficulty a means to a sense of accomplishment, not for its own sake; he prefers players call it "satisfying" over "difficult" **[snip: Game Informer 2011, PC Gamer, Metro]**.
- **Death must be understandable.** In 2024 he described the goal that a player who dies can see why, so it feels justified **[snip: Game Informer 2024]**. This is the design test: after a death, can the player name what to change?
- **Recoverable loss with suspense.** Demon's Souls' soul recovery: if lost souls could be recovered anytime there would be no suspense or accomplishment **[snip]**.
- **Readable enemy attacks**, committed animations and stamina make combat a tempo duel rather than button mashing.
- **Discovery and shortcuts** open the world; levels loop back to bonfires.
- Hit feel, camera shake, sound on contact: [[game-feel]].

### Difficulty and onboarding
- Teach through a safe first area: a weak enemy that demonstrates the attack tell, a low-risk drop to show falling, an early optional hard boss. Notes in the text are optional.
- Miyazaki: apologetic to people frustrated, but sees difficulty as central; he has said making Elden Ring easier would break it **[snip: PC Gamer, VideoGamer]**. Lesson **[rule]**: if you add an easy option, protect the identity with tools like summons, not just a damage slider.
- Provide a lock-on camera, readable HUD, and a way to retry the boss fast.

### Hits vs flops
- **Saturation numbers**: VG Insights counted 9 Steam games tagged Soulslike launching in 2015 and 371 in 2024, mostly indie; a partial-year 2025 count of 207 was read by one report as saturation easing, but that is not a full-year comparison **[snip: Game World Observer, VGI report summaries]**. Black Myth: Wukong is reported as the best-selling Soulslike on Steam of the last decade **[snip]**. Median revenue above $59,000 is a headline figure from a WN Hub piece; the body was paywalled, sample unknown **[src: headline only]**.
- **Why indie soulslikes flop** **[snip]**: commentary says reviews are often lackluster because of "janky controls". Combat feel is the product; it is harder than it looks.
- Prices: most AAA entries launched at $39.99-$69.99 on Steam **[snip]**. No indie price figure found.
- Zukowski's data does not break out soulslike; his "winner take all" pattern in other action genres applies by analogy only **[rule]**.

### Audience and discovery
- Players: Challenge-motivated (Quantic Foundry: Challenge players like skill-heavy games) and lore/completionist fans **[snip]**. Large streamer and speedrun communities (no-hit runs, boss challenges).
- Discovery: Steam Soulslike tag, boss-fight clips, "X meets Dark Souls" hooks ([[short-form-video]]). Differentiation is required: Souls-like + a twist (setting, movement, co-op, turn-based) or you disappear in a crowded tag.

### Monetization
- Premium, with DLC expansions (Elden Ring-style) **[rule]**. Indie: $10-$30 **[rule]**. F2P is rare and clashes with the fairness feeling. Roblox: "soulslike" experiences exist; shop items must not sell wins **[rule]**.

### Solo-dev scope
- **Very hard solo.** A good soulslike needs animation for player + each enemy, hitbox/timing tuning, camera and lock-on, level design with shortcuts, bosses, UI and balance **[rule]**.
- Realistic solo cut: **boss-rush** or a very short dungeon: 3-5 bosses, one weapon, one area, stylized or low-poly. Boss rush is the best scope because it drops open-world and enemy variety.
- 2D soulslikes (Hollow Knight-like) reduce animation and camera cost but still need boss design.

### Minimum fun prototype
A flat arena, a dodge roll with i-frames, one light attack, a stamina bar, one boss with three telegraphed attacks and a 5-second reset. Success: a friend dies, says "I see what I did wrong", and tries again without prompting.

### Examples (own words)
- **Dark Souls**: interconnected world, shortcuts, bonfires, deliberate pace.
- **Elden Ring**: the same combat in a huge open world with more build freedom.
- **Hollow Knight**: 2D Metroidvania with a Souls-like death and recovery system **[rule]**.
- **Lies of P / Black Myth: Wukong**: larger-studio entries showing the genre's high-end budget **[snip]**.

## Gotchas
- Broken hit detection or camera fighting you ends the game for most players.
- Telegraphs that are too long feel slow; too short feel unfair.
- A boss that depends on RNG kills the "understand why I died" test.
- Scope creep: each new weapon type multiplies animation.

## Related
- [[game-feel]] — hit-stop, camera shake, hit feedback
- [[genre-platformer]] — death-teaches at a faster tempo
- [[game-onboarding-and-accessibility]] — difficulty options and teaching
- [[scoping-and-mvp-triage]] — cut to boss rush
- [[game-ui-by-genre]] — action RPG HUD basics
- [[gl-npc-design]] — boss and enemy AI patterns
- [[gl-player-design]] — stamina, health and checkpoint respawn

## Sources
- Game Informer, Afterwords: Dark Souls https://www.gameinformer.com/b/features/archive/2011/11/12/afterwords-dark-souls.aspx (search summary)
- Game Informer, Miyazaki on difficulty (2024) https://gameinformer.com/interview/2024/06/24/from-softwares-hidetaka-miyazaki-discusses-the-studios-approach-to-difficulty (search summary)
- PC Gamer, Dark Souls director on easy mode https://pcgamer.com/dark-souls-director-ponders-easy-mode-wants-survival-to-be-satisfying-rather-than-difficult (search summary)
- Game World Observer, soulslike growth https://gameworldobserver.com/2025/10/14/the-number-of-souls-like-games-is-rapidly-increasing-on-steam-study (search summary)
- VGI soulslike report https://gamedevreports.substack.com/p/vg-insights-souls-like-games-on-pc (search summary)
- WN Hub, median revenue https://wnhub.io/news/stores-and-publishing/item-51892 (fetched, headline only; paywalled)
- All checked 2026-12-03
