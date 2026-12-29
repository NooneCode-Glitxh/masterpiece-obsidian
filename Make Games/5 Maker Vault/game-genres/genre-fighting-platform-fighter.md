---
description: 'Fighting games and platform fighters (Smash, Melee, Rivals of Aether): what creates depth, speed and skill expression, Sakurai on Melee, MultiVersus failure, netcode and scope reality for a solo dev. Read before designing a 1v1 or platform-fighter game.'
tags: [game-genres]
updated: 2026-12-03
---
# Genre: fighting games and platform fighters

Tags: **[src]** = page I fetched; **[snip]** = search summary only; **[rule]** = my judgment, unsourced. This note leans on Melee as the benchmark.

## How-to / examples

### Fantasy and loop
- Fantasy: out-think and out-execute one human opponent in a duel; every win is yours alone.
- Second: input, hit, block or whiff, reaction. Minute: a neutral-game exchange then a punish ("conversion"). Session: best-of-3 sets, a night of friendlies or a bracket **[rule]**.
- Traditional fighters win by depleting health. **Platform fighters** (Smash, Rivals of Aether, MultiVersus) win by knocking opponents off the stage; damage % raises knockback. That one change gives more movement, recovery and edge-guarding **[snip: Wikipedia Melee summary]**.

### What makes it fun (levers)
- **Speed and skill exchange.** Sakurai said Melee's popularity rested fundamentally on its speed, and called "the dazzling exchange of skills" its most exhilarating aspect **[src: Nintendo Dream 2002 via Source Gaming]**.
- **Hidden depth.** Sakurai teased advanced techniques without full explanations so players found secrets themselves (the source reads his air-dodge wording as maybe hinting at wavedashing, speculation) **[src]**. Melee's tech skill (wavedash, L-cancel) came from physics interactions the team did not plan as a ladder.
- **Build a roster around movesets.** Fornace of Rivals of Aether said he designed characters around movesets rather than movesets around characters, kept the game offense-focused with fewer defensive options than Smash, and balanced for competitive 1v1 **[snip: GamesBeat / Game Developer]**.
- Hit-stop, screen flash, sound weight: [[game-feel]]. Input delay and display lag matter more here than anywhere: [[pcwin-input-and-display-latency]].
- Motivation: Quantic Foundry's fighting-genre report found Competition and Challenge strongly linked (r = .89) **[snip]**. These are players who want ranked proof.

### Difficulty and onboarding
- Sakurai regretted that Melee "was just too difficult" and became a Smash for hardcore fans; he says appealing to beginners is vital **[src]**. The genre's persistent problem: depth for experts, welcome for newcomers.
- Tools that help: a short combo trials/tutorial, training mode with input display and frame data, simple special-move inputs, a casual mode, and bots **[rule]**. UI notes: [[game-ui-by-genre]].

### Hits vs flops
- **MultiVersus**: free-to-play crossover platform fighter by Player First Games (Warner Bros). Relaunch in 2024 peaked above 114,000 concurrent; year-long open beta followed by a 1.0 players felt differed from the beta, monetization criticized, WB reportedly wrote down about $100M, Season 5 announced as last, servers closed 30 May 2025 **[snip: Gizmodo, PC Gamer, Shacknews, TheGamer summaries; sources are news/opinion, not a postmortem]**. Lesson **[rule]**: a recognizable IP gets the first week, not the tenth; retention, monetization trust and a stable balance get the tenth.
- **Rivals of Aether**: a small-team platform fighter that launched in Steam Early Access in 2015 and has a sequel from Aether Studios **[snip]**. Evidence that a focused indie platform fighter can last years; sales numbers not found.

### Audience and discovery
- Players: highly competitive, community-bound (Discord, Twitch, local scenes, tournaments). Games live by their scene: Melee thrives 20+ years on.
- Discovery: tournament streams, YouTube combo clips, Steam tags (Fighting, Platform Fighter, Competitive), friend-group word of mouth. The loop where people teach each other is the marketing ([[discord-community]]).

### Monetization
- Premium: $20-$60 for traditional fighters with DLC characters (price bands from memory, check **[rule]**). Indie platform fighters: $15-$30 **[rule]**. F2P is hard in the genre; MultiVersus is the example that failed with it. Cosmetics/colors/stages are the safe sell; selling characters splits the player pool.

### Solo-dev scope
- The hardest genre here to do alone: every character is a moveset, animations, hitboxes and balance matrix; matchup count grows quadratically **[rule]**.
- Netcode: rollback is the expected standard for online; see [[small-multiplayer-netcode]]. Local-only is a legitimate first release.
- Cut to: 4 characters, 1 stage layout, local 2P + a basic CPU, one great feeling core.

### Minimum fun prototype
Two grey capsules on a flat stage with ledges: run, jump, double jump, one attack with startup/active/recovery frames, knockback scaling with damage, a blast zone. Test for 30 minutes with a friend on a controller. Success: they want to play a rematch for no prize. Only then add a second character.

### Examples (own words)
- **Super Smash Bros. Melee**: fast, deep, awkward to learn, still tournament-alive; the benchmark for movement-based skill.
- **Rivals of Aether**: offense-heavy 2D platform fighter, built competitive-first with sprite-style art.
- **MultiVersus**: crossover cartoon fighters in 2v2; big launch, then closed.
- **Street Fighter / Tekken / Guilty Gear** (traditional): depth through frame data and combo systems; need big teams.

## Gotchas
- Fixed 60 fps simulation and deterministic logic are required for rollback; retrofitting later is painful.
- Balance by spreadsheet fails; balance by the loudest community also fails. Pick a design lead.
- Roster hype: a game ships with its current character count forever as the first review line.
- Do not tune hit-stop by eye on a 144 Hz display only; test at the sim rate.

## Related
- [[game-feel]] — hit-stop and impact recipes
- [[game-ui-by-genre]] — fighting HUD and remap
- [[small-multiplayer-netcode]] — rollback vs delay
- [[pcwin-input-and-display-latency]] — why 3 frames matter
- [[genre-shooter]] — other competitive 1v1/arena genre
- [[rbx-genre-battlegrounds-pvp]] — anime battlegrounds as Roblox's fighting genre
- [[gl-input-design]] — buffering and frame-tight input design
- [[time-perception-and-sync-thresholds]] — how much input lag players can feel
- [[gl-player-design]] — health, damage and ability design

## Sources
- Source Gaming, Sakurai on Melee (Nintendo Dream 2002) https://sourcegaming.info/2015/08/10/sakuraimelee/ (fetched 2026-12-03)
- Source Gaming, Sakurai on balance https://sourcegaming.info/2016/04/09/sakurai-on-balance/ (search summary)
- GamesBeat, Rivals of Aether creator https://gamesbeat.com/rivals-of-aethers-creator-details-his-smash-bros-inspirations/ (search summary)
- Gizmodo, MultiVersus limits of IP https://gizmodo.com/multiversus-shows-the-limits-of-ip-crossover-bonanzas-2000609542 (search summary)
- VGC, MultiVersus closes https://www.videogameschronicle.com/news/multiversus-officially-closes-down-and-is-delisted-today/ (search summary)
- Quantic Foundry https://quanticfoundry.com/ (search summary)
- All checked 2026-12-03
