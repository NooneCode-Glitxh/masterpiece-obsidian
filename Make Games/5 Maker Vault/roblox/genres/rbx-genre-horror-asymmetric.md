---
description: 'Asymmetric and infection horror on Roblox (killer vs survivors, Piggy, Forsaken, infection-tag rounds): round loop, balance, lobby fill, monetization, minimum prototype and mass-production notes. Read before designing a round-based hunter game.'
tags: [roblox, genre]
updated: 2026-12-03
---
# Genre: horror, asymmetric / infection

Tags: **[src]** page read; **[snip]** search snippet / secondary only; **[vendor]** fan/stat/marketing site; **[rule]** my judgment. Chart numbers are third-party snapshots (see roblox/genres/_index.md). Co-op run horror is in [[rbx-genre-horror-coop]].

## How-to / examples

**What it is.** Round-based: one or a few hunters versus many survivors; survivors do objectives and escape, hunters eliminate them. "Infection" is the variant where eliminated players become hunters, so the hunter side snowballs. Piggy added a player-controlled killer role drawing on Dead by Daylight **[src: Game Developer 2022]**; Forsaken is described as eight survivors versus one killer with generators, stamina, pallets and exits **[vendor]**.

**Core loop.** Second: move, hide, hear, flee or hunt. Minute: finish an objective or catch someone. Session: a 4-8 minute round, then intermission and next role. Infection round: survive until the timer or last-one-standing **[rule]**.

**The fantasy.** Survivor: "I outplayed the monster." Hunter: "I am the monster." Having both is why the same game keeps people in queue.

**What makes it fun.**
- Both roles must have agency. Survivors need tools (stun, hide, objective progress); the hunter needs power ramps (Forsaken killers have a Malice Meter ability **[vendor]**).
- Comeback: infection needs a handicap or rubber band so the last survivor has a fair chance and the first infected is not a dead role **[rule]**.
- Short rounds: dying early must not mean 6 minutes of watching; spectate with a mini-objective, ghost chat, or respawn as hunter (infection) **[rule]**.
- Tension curve: reveal hunter ability and map early, hide the hunter position, escalate audio as proximity grows (see [[rbx-genre-horror-coop]] craft notes).

**Session length and first 5 minutes.** Round 4-8 min **[rule]**. First join must put the player into a round within 30-60 s, even with bots filling the lobby **[rule]**. A first-time survivor should know one objective from a prompt, not a wall of text.

**Social hooks.** Friends queue as a squad of survivors; clip-worthy chases; roster of characters/killers to main; ranked or seasonal ladders **[rule]**.

**Progression/meta.** Character/killer unlocks, cosmetics and prestige skins (Forsaken added a Prestige Skin system **[vendor]**), levels, achievements. Level-gate cosmetics, not power.

**Monetization norms.** Cosmetic skins, character unlocks, VIP/private servers, round boosts, XP boosts, event passes. A pre-round shop fits the intermission window **[src: Contextual purchases doc]**. Avoid selling a hunter advantage.

**Update cadence.** New survivor/killer/map every 2-4 weeks; seasonal event; collabs (Forsaken ran an Isle collaboration event **[vendor]**).

**Top examples (own words).**
- **Piggy** (MiniToon): swaps FNAF-style robots for animal characters; keeps players with mysteries and secrets while they flee **[src]**; 11B+ visits as of 2022 **[src]**; Piggy: Intercity won Best RPG 2026 **[src: newsroom]**.
- **Forsaken** (Hytoko and Basil after an ownership change): launched Dec 25, 2024; won Best Survival at the 2025 awards per one article; ownership dispute in May 2025 shows IP and team risk; roster built from Roblox-history characters (Builderman, Shedletsky, 1x1x1x1) **[vendor]**. About 37K on the 2026-12-03 snapshot (#33) **[vendor chart]**.
- **Violence District** (about 41-45K, #24-29) and **Murder Mystery 2** (about 132-146K, #6-7) show social-deduction/asymmetric rounds still hold audience **[vendor charts]**; I did not read either.
- Infection-tag and single-hunter horror games both fit this note; either works as a prototype lane.

**Scope for a solo dev.** Medium. One role-assignment system plus a balanced map is feasible, but you need enough players in each server to feel the genre (see lobby fill). Use bots or a shorter min-player threshold at launch **[rule]**.

**Minimum fun version.** One small map, one hunter type, one survivor tool, 5 objectives, a 5-minute timer, intermission, and "infected become hunters" for an infection mode. Test with 4 people: does the last survivor moment create shouting?

## Mass-production
- **Template-ability: high.** Reuse: lobby/intermission/round state machine, role assignment, spectator, objective modules, ability framework (cooldown, meter), character unlock data table, shop. Each new game: new killer set, map, theme, sound **[rule]**.
- **Quality floor:** both sides balanced by data (win rate near 40-60% per side is a common target **[rule]**); server-authoritative hits and kills (see [[networking-and-security]]); lobby never empty (bots or fast fill); anti-exploit for teleports; clear audio cues. Imbalanced or empty lobbies kill the loop **[rule]**.
- **Fast build, solo, with a kit:** 1-2 weeks for a round loop with 2 maps and 3 hunter types; plan another week for balance passes **[rule, estimate]**.
- **Trend-driven:** medium-high; mascot and IP themes rotate. Piggy's roots and Forsaken's Roblox-lore characters show theme recycling is normal **[src/vendor]**.

## Gotchas
- Hunter hit detection should be server-side; client-only hits are exploited quickly.
- Matchmaking: Roblox has a matchmaking write-up (Inside the Tech) and servers fill by player count; do not hold rounds for too long **[snip]**.
- Instant-kill death plus long spectate drives D1 churn; give dead players something to do **[rule]**.
- Do not copy another game's killer names, maps, or art; mechanic homage is normal, asset copying is not (see [[rbx-genre-picking-for-volume]]).
- Ownership/IP disputes between co-founders hit Forsaken in 2025; write a team agreement early **[vendor]**.

## Related
- [[rbx-genre-horror-coop]] — craft and collection hooks
- [[rbx-genre-party-social]] — round-based minigame skeleton shared with this
- [[networking-and-security]] — server-side hit validation
- [[small-multiplayer-netcode]] — netcode basics
- [[monetization-and-retention]] — intermission offers
- [[gl-system-spec-template]] — spec each round system before building
- [[genre-horror]] — how fear is built and why horror suits streamers

## Sources
- Game Developer, Why are horror games so popular on Roblox (2022): https://gamedeveloper.com/design/why-are-horror-games-so-popular-on-roblox- (read)
- Rowatcher, golden age of Roblox horror (Forsaken section): https://rowatcher.com/news/the-golden-age-of-roblox-horror-how-three-games-are-redefining-survival-on-the-platform (read, vendor)
- Contextual purchases: https://create.roblox.com/docs/production/game-design/contextual-purchases.md (read)
- Roblox newsroom, 2026 Innovation Awards: https://about.roblox.com/newsroom/2026/09/2026-roblox-innovation-awards (read)
- Snapshot: https://endgametools.com/en/roblox/charts (read, 2026-12-03 15:10 UTC)
- No dev postmortem for Piggy/Forsaken/Flee the Facility found; infection design guidance is [rule]
