---
description: 'Survival and crafting co-op on Roblox (99 Nights in the Forest, Natural Disaster Survival): day/night loop, base defense, client-predicted interactions, weekly update party, 3-month build story, minimum prototype and mass-production notes. Read before building a survive-N-days game.'
tags: [roblox, genre]
updated: 2026-12-03
---
# Genre: survival / crafting co-op

Tags: **[src]** page read; **[snip]** search snippet / secondary only; **[vendor]** fan/stat/marketing site; **[rule]** my judgment. Chart numbers are third-party snapshots (see roblox/genres/_index.md).

## How-to / examples

**What it is.** Roblox lists survival as surviving or escaping environmental hazards **[src: Design for Roblox]**. The current mega-form is a co-op "survive N days/nights" game with gathering, crafting and base defense.

**Core loop.** Second: chop, mine, fight, carry. Minute: gather resources by day, build/upgrade a camp. Session: survive a night, reach the next milestone, rescue objectives. 99 Nights: up to four players survive 99 in-game nights, rescuing lost children while facing animals, cultists and The Deer, with shelters, walls and campfires protecting the camp **[vendor: Rowatcher]**. A player-count discrepancy exists between sources (4 vs up to 25); check the game page **[snip]**.

**The fantasy.** Small group versus the wilderness; the tension of the dusk timer.

**What makes it fun.**
- Day/night rhythm is the pacing device: calm gather, then pressure.
- A scary but approachable mascot enemy: the Deer was designed to be scary without alienating younger players **[src: DevForum spotlight]**.
- A fear/sanity layer and class roles (a Medic with faster revives) **[vendor]**.
- Repeatable high-reward dungeon (Cultist Stronghold, built in about two days) to farm currency **[src]**.
- Responsiveness: the dev moves most interactions to the client with server verification and rollback; works "about 99% of the time" **[src]**.

**Session length and first 5 minutes.** Sessions of 30-60+ minutes **[rule]**. First 5 minutes: spawn, one tree to chop, first tool crafted, first campfire; first danger at dusk.

**Social hooks.** Squads of up to four; reviving; shared base; clip moments (panic, jump scares) **[snip: PC Gamer summary]**.

**Progression/meta.** Characters/classes, tools, base upgrades, cosmetics, event items, diamonds currency **[src]**.

**Monetization norms.** Classes/characters, cosmetics, event store items **[src: planned wider event store]**, revives. Backlash example: July 2025 Stocks system rotated class availability and charged Robux for rerolls, drawing petitions **[vendor]**. Avoid rotating-scarcity paywalls on core roles.

**Update cadence.** Weekly updates preceded by a 45-minute sandbox "Update Party" where devs talk with players, give items and find bugs; Halloween was a three-part release **[src]**. Roblox suggests minor updates every 1-2 weeks **[src]**.

**Top examples (own words).**
- **99 Nights in the Forest** (Grandma's Favourite Games, NZ): launched June 2025 from a March 2025 game jam, about three months of dev; peak 14M concurrent; Best Survival Game 2026 **[src: DevForum spotlight, newsroom]**; about 173K on 2026-12-03 (#5) **[vendor charts]**. Team: design/art direction, programmer, builder/modeler, an additional artist and an animator **[src]**. Inspirations: the survive-N-days trend, Dead Rails, a cozy forest look **[src]**.
- **Natural Disaster Survival** (Stickmasterluke): Best Classic Game 2026 **[src]**; a round-based survival classic.
- **100 Miles Down the River** (about 43-45K, #25-27) is a survival-trip title I did not read **[vendor charts]**.

**Scope for a solo dev.** High. Map, AI, crafting UI, building, saves and server performance all multiply. Cut: no building system, one map, one enemy type, a fixed camp **[rule]**.

**Minimum fun version.** One forest, 3 resources, 3 tools, a campfire as base, one night cycle with a single enemy, one "find the lost child" objective. Playtest: do friends race to refuel the fire?

## Mass-production
- **Template-ability: medium.** Reusable: day/night cycle, resource node/respawn, inventory/crafting, enemy AI, damage/health, shop, spawn/revive, DataStore. Map and enemy art and balance are per-game **[rule]**.
- **Quality floor:** stable performance on phones (keep part, vertex and instance counts low, as 99 Nights' modeler does **[src]**); resource loops that cannot be exploited; saves; fair revives; not pay-to-skip. Broken save with long sessions is fatal **[rule]**.
- **Fast build, solo, with a kit:** 3-5 weeks for a themed reskin of a survive-N-nights game **[rule, estimate]**.
- **Trend-driven:** medium-high. "Survive N days" riffs came quickly after 99 Nights; the loop itself outlasts a theme.

## Gotchas
- Client-predicted interactions need server verification; see [[networking-and-security]].
- Shared server-side AI and many instances hurt performance; use streaming and distance-based AI **[rule]**, see [[performance]].
- Do not copy another game's creatures or names.
- Do not paywall class rotation.
- Roblox says weekly content can crowd out time for next major systems; plan cadence to capacity **[src]**.

## Related
- [[rbx-genre-horror-coop]] — scare craft and collection hooks
- [[performance]] — mobile part counts
- [[networking-and-security]] — client prediction vs authority
- [[data-and-saving]] — long-session saves
- [[small-multiplayer-netcode]] — netcode basics
- [[genre-survival-crafting]] — the survival-crafting loop and why co-op sells it

## Sources
- DevForum, 99 Nights spotlight: https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940 (read)
- Rowatcher, golden age of horror: https://rowatcher.com/news/the-golden-age-of-roblox-horror-how-three-games-are-redefining-survival-on-the-platform (read, vendor)
- PC Gamer, 99 Nights peak: https://www.pcgamer.com/games/survival-crafting/with-a-peak-player-count-of-14-2-million-99-nights-in-the-forest-has-an-audience-other-multiplayer-games-would-kill-for-to-find-these-behemoth-playerbases-you-need-to-be-on-a-platform-like-roblox/ (headline only; body unavailable)
- Design for Roblox: https://create.roblox.com/docs/production/game-design/designing-for-roblox (read)
- Recommended strategies: https://create.roblox.com/docs/get-started/strategies (read)
- Roblox newsroom, Innovation Awards 2026 (read)
- Snapshot: https://endgametools.com/en/roblox/charts (read, 2026-12-03 15:10 UTC)
