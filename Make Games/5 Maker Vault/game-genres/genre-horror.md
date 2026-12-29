---
description: 'Horror games (survival, chase, psychological, co-op): how fear is built, why horror suits indies and streamers, Phasmophobia and FNAF evidence, low-poly scope, and a one-room prototype. Read before designing a horror game or its marketing.'
tags: [game-genres]
updated: 2026-12-03
---
# Genre: horror (survival, chase, psychological, co-op)

Tags: **[src]** = page I fetched; **[snip]** = search summary only; **[rule]** = my judgment, unsourced.

## How-to / examples

### Fantasy and loop
- Fantasy: survive something you cannot beat, and tell the story after.
- Second: listen, look, hold your breath, move. Minute: a tension build and release (hide, flee, or confront). Session: one run or night (15-60 min) or a chapter-based 4-8 hour campaign **[rule]**.
- Sub-types: **survival** (scarce ammo and items), **chase/stalker** (an enemy hunts you), **psychological** (reality unreliable), **co-op** (friends investigate, scream together; Phasmophobia).

### What makes it fun (levers)
- **Scarcity and uncertainty**: not knowing where the threat is, and having too little to deal with it. Alert, then relief, then dread resets.
- **Sound carries it.** Audio does most of the work **[rule]**: silence, distant steps, a sound from the wrong direction.
- **Limited vision**: darkness, fog, flashlight cones, camera feeds. FNAF turned a tiny budget into the mechanic: a one-man build with a locked viewpoint **[snip: Game Developer / commentary pieces]**.
- **Players react on stream.** Zukowski argues horror's emotional impact is why streamers love it: it makes creators act silly and their fans love that **[snip]**.
- **Diegetic UI** adds dread by removing overlay bars; costs efficiency. Dead Space spine bar example in [[game-ui-by-genre]].
- Look: low-poly and PSX-style shading is cheap, atmospheric, and forgiving; see [[moody-3d-look-godot]] and [[blender-lowpoly-and-psx-modeling]].

### Difficulty and onboarding
- Teach through the first scare: the player should learn the one rule (hide, light, listen) before the first threat.
- Fear fatigue: dread must be earned and varied. FNAF's own critics note that once you know the timing a jump scare works identically every time **[snip]**. Rotate threat behavior, not volume.
- Accessibility: subtitles for key audio cues, a brightness slider, an option to reduce flashes and shake ([[game-onboarding-and-accessibility]]).

### Hits vs flops
- **Phasmophobia** (Kinetic Games, started by solo dev Daniel Knight): Steam Early Access 2020; crossed 20M copies in Oct 2024 around its console early-access launch; Kinetic announced 30M in 2026 per press coverage; price moved from $13.99 to $19.99; PewDiePie, Markiplier, JackSepticEye and others spread it; still in Early Access **[snip: PC Gamer, GamesPress, Gematsu, Notebookcheck summaries]**. The pattern: co-op + voice recognition + friends screaming = streamer content.
- **Five Nights at Freddy's**: one-man work by Scott Cawthon; Let's Play reactions spread it; one of the best-selling indie games ever, within months **[snip]**. Also the reason jump-scare-only clones flood the genre.
- Zukowski: horror is a "consistent favorite" on Steam, and most strong indie hits are in genres people do not typically make; he warns this is not a guarantee **[snip: his posts and interview summaries]**. Not backed by numbers in what I read; verify on SteamDB before leaning on it.
- Flop pattern **[rule]**: asset-flip horror with random jump scares and no mechanic or hook; indistinguishable capsule art.

### Audience and discovery
- Audience skews toward people who want a shared spike of adrenaline: groups of friends, streamers, Halloween-season buyers. Quantic data did not isolate horror in what I read **[snip]**.
- Discovery: Steam horror tag and Haunted House fest, demo vetted by streamers, YouTube thumbnails (face reaction), itch.io horror jams, short clips ([[short-form-video]]). Roblox horror (chase, co-op) is a separate, large audience; check rbx genre notes if present.

### Monetization
- Premium indie: $5-$20 for short/mid games; Phasmophobia $19.99 shows the upper range **[snip]**. DLC maps and cosmetics for co-op; F2P on Roblox with shop items and revive purchases **[rule]**. Do not sell fear relief in ways that break dread; sell cosmetics.

### Solo-dev scope
- Good fit **[rule]**: short, one-location, one-enemy designs; the player's fear fills what you do not build. A 1-4 hour game is a viable first commercial scope.
- Co-op horror needs netcode and voice: [[small-multiplayer-netcode]]; it is the highest reward and risk.
- Procedural levels beat hand-built for replay but cost tooling.

### Minimum fun prototype
One dark room, a flashlight, a door, one enemy that hunts by sound, a hiding spot. Success: someone playing with headphones flinches without you adding a jump scare. If it only works with a loud sting, the design is not working.

### Examples (own words)
- **Phasmophobia**: team of ghost hunters in a house; you gather evidence and speak to the ghost, whose anger rises with your fear.
- **Five Nights at Freddy's**: you sit in an office watching cameras while animatronics creep closer; scarcity of power is the pressure.
- **Dead Space**: UI built into the hero's suit and world.
- **Buckshot Roulette**: a short-run tabletop horror with a tiny room and big reactions ([[game-ui-by-genre]]).

## Gotchas
- Horror dies on a stable 60 fps with bad audio; mix on headphones and speakers.
- Reused jump-scare timing becomes a joke by minute 20.
- Players who watch a stream may skip the game; rely on co-op and unpredictability.
- Content warnings and gore settings affect store rules on Roblox and consoles.

## Related
- [[game-ui-by-genre]] — diegetic vs overlay for horror
- [[moody-3d-look-godot]] — low-fi dark look in Godot
- [[blender-lowpoly-and-psx-modeling]] — PSX asset pipeline
- [[game-feel]] — audio variation and camera effects
- [[small-multiplayer-netcode]] — co-op horror cost
- [[gl-npc-design]] — perception and chase AI for the monster
- [[gl-audio-design]] — adaptive music and positional scares
- [[rbx-genre-horror-asymmetric]] — killer-vs-survivors and infection rounds on Roblox
- [[rbx-genre-horror-coop]] — Doors-style room and floor horror on Roblox
- [[game-and-environmental-narrative]] — telling the story through rooms and objects

## Sources
- Zukowski interview summary (Steam genres, horror) https://www.gamesradar.com/games/steam-expert-hails-pc-gaming-golden-age-of-rough-but-fun-games-that-devs-can-make-quickly-and-players-love-from-peak-to-megabonk-steam-players-want-fun-first (page body truncated; fetched 2026-12-03)
- Zukowski, horror posts https://howtomarketagame.com/?p=3354 (search summary)
- Phasmophobia 20M https://gamedeveloper.com/press-release/over-20-million-sold-across-all-platforms (search summary)
- Phasmophobia 30M https://www.notebookcheck.net/Phasmophobia-hits-30-million-sales-as-Crimson-Eye-returns-and-Steam-is-already-calling-it-another-grindfest.1425352.0.html (search summary)
- PC Gamer, Phasmophobia top seller https://pcgamer.com/indie-ghost-hunter-phasmophobia-is-a-steam-top-seller (search summary)
- Game Developer, Examining the FNAF experience https://www.gamedeveloper.com/design/examining-the-five-nights-at-freddy-s-experience (search summary)
- All checked 2026-12-03
