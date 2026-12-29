---
description: 'Co-op and run-based horror on Roblox (Doors, Dandy''s World style): room/floor loop, scare craft, collection retention, pre-run shop, weekly updates, minimum prototype and mass-production notes. Read before building a chase or survive-the-run horror game.'
tags: [roblox, genre]
updated: 2026-12-03
---
# Genre: horror, co-op run (Doors, Dandy's World style)

Tags: **[src]** page read; **[snip]** search snippet / secondary only; **[vendor]** fan/stat/marketing site; **[rule]** my judgment. Chart numbers are third-party snapshots (see roblox/genres/_index.md). Asymmetric and infection horror is in [[rbx-genre-horror-asymmetric]]; survive-N-nights in [[rbx-genre-survival-coop]].

## How-to / examples

**What it is.** A team moves through a sequence of spaces (rooms, floors) completing tasks while something hunts them. Roots: Five Nights at Freddy's-style hunters, plus nextbot chase games **[src: Game Developer 2022 piece]**.

**Core loop.** Second: move, listen, react to a cue. Minute: finish a room/task (open door, repair machine) without being caught. Session: reach the next floor or the end; collect the meta (trinkets, characters). Dandy's World: teams of up to eight repair machines with timing skill checks while evading hostile counterparts **[vendor: Rowatcher]**.

**The fantasy.** "We survived something terrifying together, and we have the clip." Fear is shared, which is why it spreads on YouTube/TikTok **[snip]**.

**What makes it fun (craft).** From a DevForum horror guide (FROGMIRE, updated Sept 2025) **[src]**:
- Ambient sound first (creaks, pipes, breathing); original music optional.
- Light to guide and to mislead; avoid blur/depth-of-field.
- Alternate tension and release; give safe rooms.
- Enemies should not look like standard avatars; give them behavior beyond wandering; instant-kill is less fun than injure; do not repeat the same jumpscare every death.
- Break a rule the player learned (a safe room becomes unsafe) for unease.
Other craft: telegraph danger with sound before sight **[rule]**; the threat reacts to player noise (Evade's monster reacts to sound and heartbeat) **[src: Game Developer]**.

**Session length and first 5 minutes.** Run length 10-30 min, with the first scare inside 60-90 s and the first win/loss inside the first session **[rule]**. Skip tutorial text; show a prompt on first interactable (Roblox onboarding doc: highlights and timed hints) **[src]**.

**Social hooks.** Co-op reliance (revive, carry, split tasks); proximity voice is not required; reaction clips; friend invites. Dandy's World chose no rewards for sabotaging others, team-first **[src]**.

**Progression/meta.** Collection hooks keep retention: Dandy's World has 33 Toons paired with 33 Twisteds, trinkets, a Research mechanic (lore at 50%, trinkets at 100%), and seasonal event Toons/floors **[src + vendor]**. Players control Toons rather than avatars **[src]**. This matters because Roblox now scores D1, D2-7 and D8-28 retention **[src: Roblox newsroom 2026-06]**; a pure scare run has D1 but no D28.

**Monetization norms.** A pre-run shop selling a consumable currency with stated benefits (Doors) **[src: Contextual purchases doc]**; revives/extra lives, cosmetics, character unlocks, event passes, VIP servers. Keep consumables optional so skilled players still win **[rule]**.

**Update cadence.** Event floors/characters seasonally (Easter, Christmas for Dandy's World; a Christmas floor built from player requests became a fan favorite **[src]**). Weekly if staffed.

**Top examples (own words).**
- **Doors** (LSPLASH): rooms generated procedurally per run **[snip, from fan guide, unverified]**; won Best Use of Audio at the 2026 Innovation Awards **[src]**, which tells you sound is the product.
- **Dandy's World** (BlushCrunch / Qwelver): alpha June 2024; reached about 875K peak concurrent during the first Easter event versus a dev goal of 1,000; 19 handmade floors, replay variety from floor + enemy combos; growth came from word of mouth, friends and fan content **[src: DevForum spotlight]**. About 58-60K on 2026-12-03 (#18-19) **[vendor charts]**.
- **Evade** (about 41.5K, #28 on the snapshot) and **Piggy** (11B+ visits as of 2022) are chase classics **[src: Game Developer, vendor chart]**.

**Scope for a solo dev.** Medium. A solo dev can ship a 3-room run with one enemy in a week or two; polish (audio, lighting, enemy behavior) is the work. Roblox's pathfinding does the hard work for small teams (MiniToon via Game Developer) **[src]**.

**Minimum fun version.** 3 rooms, one enemy with sound-telegraphed approach, one task per room, one safe room, a revive, a win screen. Playtest in the dark with headphones: does a friend shout at the enemy cue?

## Mass-production
- **Template-ability: high.** Reuse: room module streamer, door/prompt system, enemy AI (pathfinding, hearing, patrol), interaction tasks, revive, run state machine, pre-run shop, spectate. New game = new enemies, rooms, sound **[rule]**.
- **Quality floor:** enemy must be fair and readable; audio must be mixed (a loud bug is not a scare); run must never softlock; performance on phones (low part counts, as the 99 Nights team does) **[src]**. Cheap jumpscares with no build-up read as slop and clip badly **[rule]**.
- **Fast build, solo, with a kit:** 1-2 weeks for a 10-room themed run with 2 enemies **[rule, estimate]**.
- **Trend-driven:** medium-high. Mascot-horror and nextbot trends turn over in months, while the run structure is stable. Dandy's World's own genre grammar (cute toons + horror) is what spread **[vendor opinion]**.

## Gotchas
- Instant-kill with no counterplay kills retention; add injury states **[src]**.
- Dark scenes unreadable on mobile at low brightness; keep a minimum ambient and a flashlight or aid **[rule]**.
- Collecting meta needs a real save: see [[data-and-saving]].
- Jumpscare sound is loud; mix and offer a volume or low-scare option for younger players **[rule]**.
- Spam of paid revives reads as a cash grab. 99 Nights faced petitions over Robux rerolls on its class stock system in July 2025 **[vendor]**.

## Related
- [[rbx-genre-horror-asymmetric]] — killer vs survivors and infection modes
- [[rbx-genre-survival-coop]] — 99 Nights style, day/night base defense
- [[moody-game-art]] — art direction for dark games
- [[game-feel]] — hit/scare timing
- [[monetization-and-retention]] — consumables, revives
- [[genre-horror]] — scare craft and co-op horror outside Roblox

## Sources
- DevForum, Guide to making better horror experiences: https://devforum.roblox.com/t/guide-to-making-better-horror-experiences/2212571 (read)
- Game Developer, Why are horror games so popular on Roblox (2022): https://gamedeveloper.com/design/why-are-horror-games-so-popular-on-roblox- (read)
- DevForum, Dandy's World spotlight: https://devforum.roblox.com/t/creator-spotlight-how-qwelver-dreamed-up-dandy’s-world/3639226 (read)
- Rowatcher, golden age of Roblox horror: https://rowatcher.com/news/the-golden-age-of-roblox-horror-how-three-games-are-redefining-survival-on-the-platform (read, vendor, undated stats)
- Roblox newsroom, 2026 Innovation Awards: https://about.roblox.com/newsroom/2026/09/2026-roblox-innovation-awards (read)
- Roblox newsroom, discovery (2026-06): https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox (read)
- Contextual purchases: https://create.roblox.com/docs/production/game-design/contextual-purchases.md (read)
- Doors design claims: search results only; no primary LSPLASH interview found (2026-12-03)
