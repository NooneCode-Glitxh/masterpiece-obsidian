---
description: 'Racing and movement games (arcade racers, time-attack like Trackmania, rally sims, speedrun-style movement): what makes handling fun, instant restart, ghosts, a small indie market, and solo scope. Read before building anything where speed and lines are the point.'
tags: [game-genres]
updated: 2026-12-03
---
# Genre: racing and movement

Tags: **[src]** = page I fetched; **[snip]** = search summary only; **[rule]** = my judgment, unsourced. This note also covers "movement as the game" (speed, flow, parkour), since the design levers are shared.

## How-to / examples

### Fantasy and loop
- Fantasy: you are at the edge of control at speed, and the line you chose is yours.
- Second: steer, brake, drift, correct. Minute: a corner sequence or a lap. Session: 10-20 laps or a stage rally, then a season/cup **[rule]**.
- Sub-types: **arcade racer** (Mario Kart style, items, forgiving), **time-attack/stunt** (Trackmania: no collision, pure line), **sim/rally** (art of rally, weighty cars), **movement-first** (a character or vehicle where moving fast through space is the reward).

### What makes it fun (levers)
- **Instant restart.** Nadeo's team names speed, fun and restarting a level with a single button as key traits of Trackmania **[snip: Firebrand interview, quoting the series]**. Retry cost sets whether players grind a tenth of a second.
- **Learnable lines and ghosts.** Nadeo's Castelnerac said racing has a "loneliness when you practice" problem; ghosts of faster players let you learn lines asynchronously **[snip: PCGamesN, review summary]**.
- **Player-made content**: his framing is that players can create modes and tracks, so the game is a platform **[snip]**. Track editors extend life without your content cost.
- **Handling that is readable**: you should feel why you lost a tenth. Tuning knobs (grip, drift angle, boost) are the equivalent of platformer jump numbers; see [[game-feel]] and, for movement-as-mechanic thinking, Mark Brown's GMTK video "How to Turn Movement into a Game Mechanic" **[snip: transcript listing; not read]**.
- **Camera and FOV** change perceived speed dramatically; add speed lines/audio pitch rather than just raising the number **[rule]**.

### Difficulty and onboarding
- Arcade racers use rubber-banding and items to keep the field close and let weaker players win; time-attack uses medals (bronze/silver/gold/author) as skill ladder **[rule]**.
- Show a braking line or ghost hint for new players. Include controller + wheel support; remap ([[game-onboarding-and-accessibility]]).
- First minute: car moves, one corner, one repeatable win.

### Hits vs flops
- **Trackmania** (Nadeo/Ubisoft): long-running series; the AV Club argues that earlier ecosystem choices muddied momentum (13 games over 11 years in one count) **[snip]**. A 2020 remake and a free-to-start model followed **[snip]**. Lesson **[rule]**: fragmenting the community across versions hurts a genre that depends on a shared leaderboard.
- **art of rally**: stylized top-down rally by Funselektor Labs (maker of Absolute Drift). Third-party estimate ~170.5k Steam copies and ~$2.6M gross at about $25 base price, 92% positive from ~6,500 reviews, peak concurrent 443-477 **[snip: Raijin and SteamDB; estimates, medium confidence]**. A signal that a stylish, focused racer can do well in a niche, but with a small live population.
- I did not find a published indie racing market-size study; treat the niche as small but loyal **[rule]**.

### Audience and discovery
- Players: car fans, speedrunners, time-attack competitors. Quantic's Competition/Challenge cluster applies; sim players often differ from arcade players **[rule]**.
- Discovery: clips of perfect runs and funny crashes ([[short-form-video]]), Steam tags (Racing, Rally, Arcade, Driving, Time Attack), racing sim communities, YouTube. A strong visual style helps (art of rally's look was the hook) **[rule]**.

### Monetization
- Premium: $10-$30 for stylized indies (art of rally ~$25) **[snip]**. Car/track packs as DLC. F2P works for track-driven platforms (Trackmania moved to free/club subscription) and mobile racers with gacha cars **[snip/rule]**. Roblox racing: gamepasses for vehicles and boosts.

### Solo-dev scope
- **Feasible if scoped to one car, 10 tracks, no AI** (time-attack with ghosts). AI opponents, car physics tuning and licensed cars blow up scope **[rule]**.
- Track editor + procedural tracks multiply content; ghosts need deterministic replays and input recording.
- Online leaderboards (async) are cheap compared to real-time multiplayer ([[small-multiplayer-netcode]] if you do want live).

### Minimum fun prototype
A single kinematic car with grip/drift tuning on a flat plane with cones, a lap timer, and an instant-restart key. Success: driving cones for 5 minutes is fun with no tracks. Then add one hairpin and one jump; record a ghost.

### Examples (own words)
- **Trackmania**: cars as pure physics toys on stunt tracks, one-button restart, world records chased to the thousandth.
- **art of rally**: low-poly rally with a calm look and cars you slide through forests.
- **Mario Kart**: items and rubber-banding keep a pack close; accessible and social **[rule]**.
- **Movement-first examples**: speedrun-friendly platformers and movement shooters; see [[genre-platformer]] and [[genre-shooter]].

## Gotchas
- Physics at variable frame rate makes replays and ghosts desync; fixed timestep.
- Rubber-banding too strong feels like a lie; too weak loses casual players.
- Car models are pricey to make; stylized low-poly keeps cost down ([[blender-lowpoly-and-psx-modeling]]).
- Controller deadzone and steering curve decide feel before the car does.

## Related
- [[game-feel]] — camera, FOV, feedback tuning
- [[genre-platformer]] — movement tuning mindset
- [[small-multiplayer-netcode]] — ghosts vs live racing
- [[blender-lowpoly-and-psx-modeling]] — cheap car assets
- [[game-ui-by-genre]] — keep the HUD out of the way
- [[gl-player-design]] — controller and camera design
- [[math-vectors-and-transforms]] — velocity, drift angles and steering math
- [[math-numerical-gotchas-and-fixed-timestep]] — fixed timestep so runs and times stay consistent

## Sources
- PCGamesN, Nadeo on loneliness of practice https://pcgamesn.com/nadeo-racing-games-dont-make-good-esports-because-loneliness-when-you-practice (search summary)
- Game Developer, Firebrand Games interview https://www.gamedeveloper.com/game-platforms/interview-firebrand-games-hits-the-gas-on-ds-racing (search summary)
- AV Club, Trackmania momentum https://www.avclub.com/inside-trackmania-talking-with-nadeos-florent-cast (search summary)
- Raijin, art of rally https://raijin.gg/app/550320/art_of_rally and SteamDB https://steamdb.info/app/550320 (search summary; estimates)
- GMTK, How to Turn Movement into a Game Mechanic (title only)
- All checked 2026-12-03
