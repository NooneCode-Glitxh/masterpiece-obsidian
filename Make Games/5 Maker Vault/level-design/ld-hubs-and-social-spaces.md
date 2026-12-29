---
description: 'Designing hangout, lobby and casino-floor spaces: flow, sightlines to attractions, where players gather, why standing-around hubs die, activities per zone, casino playground versus maze layouts. Read before laying out a hangout map or a casino floor.'
tags: [level-design, hub, social, casino, lobby, hangout]
updated: 2026-12-03
---
# Hubs and social spaces

## Recommendations
- Typical projects: a hangout-style Roblox map or a casino-floor game. Both need a space with reasons to move.
- A casino-style game here means no real money; ethics line in [[genre-casino-gambling-themed]].

## How-to / examples

**A hub needs a reason to exist.** A DevForum thread says pure hangout games barely work anymore; they need a gimmick or showcase, and the space must not be a place people just stand [community, one thread, treat as opinion]. Decide what the hangout is for (meeting, trading, showing off) before choosing features [community].

**What people do in a hub (give each its own zone)**
| Zone | Purpose | Example |
|---|---|---|
| Arrival plaza | Spawn, orient, see all exits | Wide, tall ceiling, landmark in view |
| Activity nodes | Small games, chess, easter eggs, prizes | Passive minigames give reasons to return [community] |
| Show-off / stage | Avatar showcase, emotes | Raised, visible from plaza |
| Shop / customise | Spend currency | Near spawn, easy to reach [community lobby thread] |
| Quiet corner | Chat, seat | Edge of the map, seats |
| Gateway | To rounds, minigames or other places | Clear door with signage |
Roblox's own advice: make it easy for friends to meet and build spaces for interaction, with moderation in place [src, strategies doc via search summary].

**Layout rules**
- Central spawn and visible spokes. Every spoke has a landmark visible from the plaza ([[ld-guiding-the-player]]).
- Make paths wide enough for crowds: use the greybox rule of 10 studs minimum halls (two avatars pass) and go wider in busy nodes ([[ld-3d-spaces-and-scale]]).
- Make seating and gathering spots by nodes (fire, fountain, counter). People stand where something is happening or where they can lean.
- Lobby sizes: 80x80 to 120x120 studs for about 16 players, high density [community, Mad Studio guide].
- Performance: crowded rooms cost avatars; Roblox suggests SLIM avatars and SLIM LevelOfDetail for crowded spaces [src, performance docs].

**Casino floor layout** (real-world design schools, secondary sources; mostly popular press, I did not read Friedman's book)
- Friedman's "gaming design": compact, maze-like, machines visible from anywhere, little distraction, colour to steer passages [secondary].
- Roger Thomas's "playground design": high ceilings, bright open space, clear sightlines toward the next attraction, lobby-like feel [secondary].
- A 2009 University of Guelph study reported gaming-design floors were more affected by small decor changes and playground designs more likely to encourage gambling overall [secondary, via search summary, not verified].
- For a game with no real stakes: pick playground for a hangout (readable, grand) or maze for a tense dark casino (Buckshot-like mood, see [[moody-3d-look-godot]]). Both need one landmark: a bar, a stage, a vault door.
- Table placement: one attraction per sightline; put the highest-stakes table at the end of the longest view as a weenie ([[ld-fundamentals]]).

**Flow.** Ring route round a central feature so no dead ends; side rooms off the ring. Check by playing the route in under about 30 seconds from spawn to any node [est, my target].

## Gotchas
- A huge empty plaza feels dead with 3 players. Make the space shrink (partitions) or scale with server size.
- Seats and props with Touched events or per-frame scripts add up; use a shared handler ([[rbx-reusable-game-kit]]).
- Players spawn-camp the arrival plaza if shops are in it; keep shops a few steps away.
- Casino realism can imply gambling for kids; follow platform rules before copying real casino cues ([[genre-casino-gambling-themed]]).
- Chat and crowd rules need moderation; build report hooks in.

## Related
- [[ld-roblox-maps]] — spawn and budgets
- [[ld-fundamentals]] — landmarks, loops
- [[rbx-genre-roleplay-life-sim]] — social sandbox
- [[rbx-genre-party-social]] — party lobbies
- [[genre-casino-gambling-themed]] — ethics and platform rules
- [[rbx-round-and-lobby-system]] — lobby to round flow

## Sources
- https://devforum.roblox.com/t/how-should-i-make-a-hang-out/806857 — hangout advice, checked 2026-12-03
- https://devforum.roblox.com/t/mad-studio-map-layout-design-guidebook/1246963 — lobby size, checked 2026-12-03
- https://create.roblox.com/docs/performance-optimization/design — SLIM avatars, checked 2026-12-03
- https://e-architect.com/lasvegas/meaningful-architecture-and-design-of-casinos — Friedman vs Thomas, via search summary only
- https://create.roblox.com/docs/get-started/strategies — social guidance, via search summary only
