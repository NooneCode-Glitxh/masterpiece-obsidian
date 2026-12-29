---
description: 'Platformers (precision and collectathon): the loop, the movement levers (coyote time, buffering, variable jump), forgiveness vs difficulty, why they sell badly on Steam, solo scope and a 1-day prototype. Read before designing or pitching any jump-based game.'
tags: [game-genres]
updated: 2026-12-03
---
# Genre: platformer (precision and collectathon)

Tags: **[src]** = in a page I fetched and read; **[snip]** = only in a search summary of a page; **[rule]** = my judgment, unsourced. Numbers are starting points, not laws.

## How-to / examples

### Fantasy and loop
- Fantasy: a body you fully control moving through space that is built to test that body. Mastery of movement is the reward.
- Second: run, jump, land, correct mid-air. Minute: one room or screen, fail, instant retry, clear it. Session: a chapter or world, 30-90 min, ends on a boss or a new move **[rule]**.
- Two sub-types: **precision** (Celeste, Super Meat Boy: small rooms, tight timing, death is cheap) and **collectathon** (3D worlds: explore, collect, new moves unlock more of the world). Precision is far cheaper to build.

### What makes it fun (levers)
- **Forgiveness hidden inside difficulty.** Celeste's Maddy Thorson lists the invisible help: coyote time (jump a moment after leaving a ledge), jump buffering (a press just before landing fires on the landing frame), halved gravity at the jump peak, corner correction on jumps and dashes, a 2 px wide wall-jump window (a quarter tile at 320x180), about 5 px for the super wall-jump. She says these favor the player and are why a hard game feels kind **[src: Thorson, "Celeste & Forgiveness"]**. She also says she does not think they invented any of it **[snip]**.
- **Instant retry.** Super Meat Boy's McMillen wrote that the action must never stop when you die and respawn is near instant; the team cut respawn delays **[snip: Game Developer / Destructoid summaries]**. Refenes: solid controls first, then levels that push you to the limit of them without feeling unfair **[snip: GamingBolt interview]**.
- **Tunable movement.** Mark Brown's Platformer Toolkit exposes 30+ variables (max speed, jump height, air control, deceleration, squash and stretch, coyote time) so you can feel what each does **[src: itch page]**. Open it before writing your controller.
- Feel recipes in Godot (buffer, coyote, hit-stop, particles on land): [[game-feel]].

### Difficulty and onboarding
- Teach by level design, not text: one new idea per room, safe space to try it, then a twist **[rule]**.
- Offer assists. Celeste's Assist Mode (game speed, invincibility, infinite stamina) was first named "Cheat Mode"; Thorson found that word judgmental and renamed it; the game recommends trying without it first **[snip: Vice]**. More in [[game-onboarding-and-accessibility]].
- Retry loop under about 1 s from death to control **[rule]**.

### Hits vs flops
- Flops in reviews are almost always controls: floaty, laggy or inconsistent jumps. Controls must be solid before any level is built (Refenes, above).
- Market evidence: Zukowski's VGI-based look at indies (Jan 2019 to Apr 2022) lists 2D and 3D platformers among genres indies often make that "don't do that well on Steam", and 3D platformers as winner-take-all (high top earners, low lows) **[src: howtomarketagame 2022]**. He calls it opinion that platformers were never big on PC. Data is 2022; re-check.
- Separate Zukowski finding: for 2023-2025 launches, 6-month sales per wishlist were 0.43 vs 0.82 for 2020-2022 (not platformer-specific) **[snip]**.

### Audience and discovery
- Players: skill-and-challenge seekers. Quantic Foundry's model puts "Challenge" as its own motivation, and players high in it like skill-heavy games; it is the only motivation that rises again after age 45 **[snip]**.
- Find players via: Steam tags (Platformer, Precision Platformer, Difficult), speedrun communities, short clips of a clean hard section ([[short-form-video]]), itch.io and web portals for jam-sized pieces, Game Jam hits, free demo. Collectathons also use nostalgia (retro 3D) **[rule]**.

### Monetization
- Premium, one price. Indie premium band is roughly $5-$25 **[rule; check comparable games' current Steam prices]**. No F2P fit: nothing to sell mid-run except cosmetics. DLC = extra levels or a hard "B-side" chapter **[rule]**. Web/itch: free with a paid full version, or pay-what-you-want.

### Solo-dev scope
- Precision 2D: realistic for one person, 3-9 months for 1-2 hours of content **[rule]**. The cost is level design and polish, not code.
- 3D collectathon: avoid for a first solo project: camera, animation and many moves multiply cost **[rule]**.

### Minimum fun prototype
One grey-box room, one character, run + variable-height jump + coyote + buffer + instant respawn, one spike, one moving platform. If jumping around an empty room is not already satisfying, stop. Tune with the Platformer Toolkit values as a reference. Then 5 rooms that teach one twist.

### Examples (own words)
- **Celeste**: tiny-screen mountain climb with a dash; huge forgiveness windows disguised as a hard game.
- **Super Meat Boy**: one-screen death gauntlets with near-zero respawn time; replays show every attempt at once.
- **Platformer Toolkit (GMTK)**: not a game to sell, but the best way to see which knob does what.

## Gotchas
- Building levels before the jump feels good; everything must be rebuilt.
- Tuning to your own skill: you are the worst judge after 100 attempts. Get a fresh person on it in the first week.
- Difficulty spikes with no assist option lose the casual half of the audience.
- Copying "hard" without copying the forgiveness makes it feel unfair rather than hard.

## Related
- [[game-feel]] — coyote/buffer/hit-stop recipes with numbers
- [[game-ui-by-genre]] — platformer HUD should stay tiny
- [[game-onboarding-and-accessibility]] — assists and teaching without text
- [[scoping-and-mvp-triage]] — cut a platformer to one room first
- [[genre-soulslike]] — same "death teaches" loop at a slower pace
- [[gl-input-design]] — coyote time, buffering and variable jump input
- [[rbx-genre-obby]] — obbies as Roblox's platformer genre
- [[gl-player-design]] — controller, respawn and camera design

## Sources
- Maddy Thorson, "Celeste & Forgiveness" https://maddymakesgames.com/articles/celeste_and_forgiveness/ (fetched 2026-12-03)
- GMTK Platformer Toolkit https://gmtk.itch.io/platformer-toolkit (fetched 2026-12-03)
- Chris Zukowski, "What genres are popular on Steam in 2022" https://howtomarketagame.com/2022/04/18/what-genres-are-popular-on-steam-in-2022/ (fetched 2026-12-03)
- Game Developer, McMillen "Why So Hard?" https://www.gamedeveloper.com/game-platforms/-i-super-meat-boy-i-s-mcmillen-explains-why-so-hard- (search summary only, 2026-12-03)
- GamingBolt, Super Meat Boy Forever interview https://gamingbolt.com/super-meat-boy-forever-interview-controls-levels-story-and-more (search summary only)
- Vice on Celeste Assist Mode https://www.vice.com/en/article/celeste-difficulty-assist-mode (search summary only)
- Quantic Foundry motivation model https://quanticfoundry.com/ (search summary only)
