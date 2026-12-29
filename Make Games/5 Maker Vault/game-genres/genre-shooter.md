---
description: 'Shooters (arena, extraction, hero, roguelite shooter): what makes gunplay fun, why multiplayer shooters are winner-take-all, Arc Raiders and Spectre Divide evidence, and the solo-safe versions. Read before starting any shooter or deciding single vs multiplayer.'
tags: [game-genres]
updated: 2026-12-03
---
# Genre: shooter (arena, extraction, hero, single-player)

Tags: **[src]** = page I fetched; **[snip]** = search summary only; **[rule]** = my judgment, unsourced.

## How-to / examples

### Fantasy and loop
- Fantasy: you are the most dangerous thing in the room, and your aim and decisions prove it.
- Second: aim, fire, hit confirm, reposition. Minute: an engagement (kill or die), loot or reload. Session: a match (arena/hero 10-20 min), a raid (extraction 20-40 min, risk everything you carry), or a campaign level **[rule]**.
- Sub-types behave very differently commercially: single-player/boomer and roguelite shooters are solo-feasible; hero and arena shooters need a live population; extraction needs servers, anti-cheat and a loot economy.

### What makes it fun (levers)
- **Gun feel**: instant sound, muzzle flash, recoil with a readable pattern, hit marker and hit sound on the same frame, enemy reaction (flinch, ragdoll, gibs). Recipes and numbers: [[game-feel]]; HUD priorities (crosshair and hit confirm first): [[game-ui-by-genre]].
- **Movement and map readability**: movement speed and verticality set the skill ceiling; maps must be readable in 2 seconds **[rule]**.
- **Quantic Foundry** audience data: a shooter-focused audience scored highest on Destruction (guns, chaos) and Competition (duels, leaderboards); example titles include Tarkov, Valorant, DayZ, Counter-Strike **[snip: example audience report]**. Design for chaos *and* a measurable skill race.
- **Extraction tension**: you can lose everything you carry. Embark's Soderlund said the genre had punished curiosity too quickly and Arc Raiders aimed at a more community-driven feel than betrayal-first design **[snip: Alinea Analytics summary]**.
- **Hero shooters**: team roles and abilities add counterplay; every hero adds balance cost **[rule]**.

### Difficulty and onboarding
- Multiplayer: bots, a shooting range and a skill-bracket first match; new players die in 5 seconds and quit otherwise **[rule]**.
- Remappable keys, FOV slider and crosshair options are accessibility basics ([[game-onboarding-and-accessibility]]).

### Hits vs flops
- **Winner-take-all** data: Zukowski's VGI analysis (indie, Jan 2019 to Apr 2022) lists FPS as a genre indies make often that does not sell well relative to volume, with very high top earners and a low median, blamed on multiplayer dynamics. Shoot 'em ups are in the same bucket **[src: howtomarketagame 2022]**.
- **Spectre Divide**: free 3v3 tactical shooter that shut down about six months after launch; reports say over $60M invested, 30,000 or 10,000 peak players depending on the source, 80% player loss in a month in one report, server problems at launch, $90 shop skins criticized, a VC-driven timeline **[snip: PC Gamer, GamesRadar, Insider Gaming, Kotaku summaries]**. Lesson **[rule]**: a crowded live-service shooter needs a retention reason before a marketing budget.
- **Arc Raiders** (third-person extraction): $39.99 launch price; 12.4M sold by Jan 2026 per Embark, about 16M per Nexon's May 2026 earnings report; an Alinea analyst said an extraction shooter "does not have mass-market appeal" before its numbers came in **[snip: Gematsu, GamesRadar, Notebookcheck]**. A big-team premium hit, not a template for a solo dev.

### Audience and discovery
- Core: Competition/Destruction/Challenge players, skewing male and younger per Quantic's overall data **[snip]**. Sell through YouTube/Twitch clips and streamers; a shooter's best marketing is a clip of a ridiculous kill ([[short-form-video]]).
- Steam tags: FPS, Shooter, Boomer Shooter, Roguelite, Extraction Shooter. Roblox hosts huge arena/FPS audiences (check the rbx genre notes if present).

### Monetization
- Single-player/boomer shooters: premium, about $10-$30 **[rule]**. Hero/arena: F2P with cosmetics and battle pass; the Spectre Divide skin-price backlash is the cautionary tale. Extraction: premium ($40 Arc Raiders) or F2P with cosmetics. Pay-to-win is the death of competitive trust **[rule]**.

### Solo-dev scope
- Solo-safe: single-player corridor/arena shooter, wave survival, roguelite shooter, a small co-op PvE. Server-authoritative PvP needs [[small-multiplayer-netcode]] and a population; avoid for a first release **[rule]**.
- Zukowski has a case study on Zero Sievert, a small-team top-down extraction shooter, as an example of a lower-scope way into the genre **[snip: title only; read it before relying on it]**.

### Minimum fun prototype
One room, one gun, three enemy types, a hit marker, recoil and sound. Success: shooting a wall of dummies already feels crunchy with no UI. Then add movement speed and a second gun with a different rhythm (hitscan vs projectile). Multiplayer is a later test, with bots first.

### Examples (own words)
- **Counter-Strike**: bomb-defusal rounds where one mistake is permanent and aim is the whole skill.
- **Overwatch**: hero abilities make a team fight a readable puzzle.
- **Arc Raiders**: robots on the surface, other players who may help or shoot you, escape with your haul.
- **Spectre Divide**: swap between you and a clone body in 3v3 rounds; ended fast (above).

## Gotchas
- Hit-reg and desync make a shooter feel broken even when the gun is perfect (lag compensation is a project of its own).
- Crosshair/UI at screen center blocks the view; HUD at the edges ([[game-ui-by-genre]]).
- Cheating: any popular PvP shooter attracts it; plan server authority from day one.
- Shooter population dies; design for a game still fun with 0 other players.

## Related
- [[game-feel]] — recoil, hit marker, shake numbers
- [[game-ui-by-genre]] — shooter HUD priorities
- [[small-multiplayer-netcode]] — what PvP actually costs
- [[genre-battle-royale]] — shooter + last-man-standing wrapper
- [[monetization-and-retention]] — Roblox shop flow if on Roblox
- [[rbx-genre-battlegrounds-pvp]] — Rivals and competitive shooters on Roblox
- [[gl-player-design]] — health, damage and respawn
- [[gl-visual-design]] — hit feedback and readable VFX

## Sources
- Zukowski, genres 2022 https://howtomarketagame.com/2022/04/18/what-genres-are-popular-on-steam-in-2022/ (fetched 2026-12-03)
- Quantic Foundry example audience report https://quanticfoundry.com/wp-content/uploads/2017/10/Sample-Audience-Report.pdf (search summary)
- Gematsu, Arc Raiders 12.4M https://www.gematsu.com/2026/01/arc-raiders-sales-top-12-4-million (search summary)
- GamesRadar, Arc Raiders 16M https://www.gamesradar.com/games/third-person-shooter/as-arc-raiders-devs-work-on-reactivating-the-16-million-people-who-bought-the-shooter-embark-studios-is-early-in-development-on-two-new-games/ (search summary)
- PC Gamer, Spectre Divide shutdown https://www.pcgamer.com/games/fps/spectre-divide-and-its-studio-are-shutting-down-after-just-six-months-the-industry-is-in-a-tough-spot-right-now (search summary)
- GamesRadar, Spectre Divide $60M https://gamesradar.com/games/fps/despite-more-than-usd60-million-in-investments-shroud-backed-fps-spectre-divide-and-its-dev-are-shutting-down-after-the-first-season-failed-to-cover-day-to-day-costs (search summary)
- Zukowski, Zero Sievert https://howtomarketagame.com/2023/01/30/lighting-the-zero-sievert-fuse-what-a-steam-strategist-actually-does/ (title only)
- All checked 2026-12-03
