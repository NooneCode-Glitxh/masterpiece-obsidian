---
description: 'Obby / parkour on Roblox: why the loop works, Tower of Hell and ball-obby examples, monetization norms, the solo-dev minimum version, and mistakes. Read before building any obstacle-course or skill-run game.'
tags: [roblox, genre]
updated: 2026-12-03
---
# Genre: obby / parkour

Tags: **[src]** page read; **[snip]** search snippet or secondary summary only; **[vendor]** fan/stat/marketing site, treat as approximate; **[rule]** my judgment. Chart numbers are third-party snapshots (see roblox/genres/_index.md).

## How-to / examples

**What it is.** Roblox's own genre list: players climb, jump and navigate to the end of an obstacle course **[src: Creator Hub, Design for Roblox]**.

**Core loop.** Second: jump, land, fail, retry (no tutorial needed, move + jump). Minute: clear a stage or section. Session: reach a checkpoint, a top, or a time. Progression engine is mostly mastery, not numbers **[rule]**.

**The fantasy.** "I beat the thing everyone fails." Failure is the content; each death is a lesson and a clip.

**What makes it fun (feel details).**
- Fair jumps: every gap clearable with the default WalkSpeed/JumpPower; a visible landing; no hidden kill parts **[rule]**.
- Instant respawn at the checkpoint (under ~1 s). Slow death-to-retry is the number one killer of the loop **[rule]**, see [[game-feel]].
- Clean, high-contrast geometry. One vendor article notes clean geometry also makes thumbnails readable and falls easy to clip for video **[vendor]**.
- Variation by swapping one rule, not by adding stages. Examples below.

**Session length and first 5 minutes.** Spawn directly on stage 1; first obstacle in 5-10 s; first checkpoint in under 60 s **[rule]**. About 80% of Roblox sessions are on mobile per a vendor article **[vendor]**; Roblox itself says most players are on mobile, so test every jump with a thumbstick **[src: Design for Roblox]**. Do not add a tutorial.

**Social hooks.** Racing the same server (Tower of Hell is a shared timed climb) **[src]**; leaderboards and speedrun times (SpeedBLOX tracks top-100 personal bests per map) **[vendor]**; co-op obbies that need two players **[vendor]**; "my friend is at stage 150, join him" via the join-friend button.

**Progression/meta.** Stage count, checkpoints, per-map best time, cosmetic trails/auras/titles. Skill-gated, not power-gated.

**Monetization norms.**
- Fair route: cosmetics, coins and a shop, optional power-ups. Tower of Hell added a coin currency, shop and optional power-ups in 2024 while keeping the run skill-based, and has no code-redemption system **[vendor: Rowatcher]**.
- Common obby sales (skip stage, extra checkpoint, speed/jump coil, VIP) are standard patterns **[rule]**; place offers at natural pauses (death screen, between stages) with the full Robux flow time in mind **[src: Contextual purchases doc]**.
- Skip-stage as a developer product must be granted in ProcessReceipt, see [[monetization-and-retention]].

**Update cadence.** New stage packs or a seasonal theme; the genre is easy to extend cheaply because stages are small modules. Roblox suggests minor updates every 1-2 weeks and major every 2-3 months if sustainable **[src: Recommended strategies]**.

**Top examples (own words).**
- **Tower of Hell** (YXCeptional Studios): a freshly generated tower of many sections each round, one timed attempt (an article says eight minutes), no checkpoints, falling near the top sends you down. It stays skill-pure, which is why it is the genre's reference. Visit counts reported anywhere from 22B to 27B+ depending on the source; treat as "tens of billions" **[vendor/snip]**. It descends from Kiddie's Towers of Hell (2018) **[snip]**. It did not appear in the top 40 of the 2026-12-03 snapshot I read, so its scale is historical.
- **Obby But You Are a Ball** (Planetarium Dev): swaps the avatar for a physics sphere across 120 stages; a November 2022 YouTuber video made it viral and spawned follow-ups **[vendor]**. The lesson: change the movement verb and the same obby feels new.
- **Natural Disaster Survival** (Stickmasterluke) won Best Classic Game at the 2026 Innovation Awards **[src: Roblox newsroom]**: a survival-obby cousin that has lasted for years because every round is a short, readable scenario.
- **+1 Speed Keyboard Escape** (SecretVerse Studio) won Best Party & Casual Game 2026 **[src]**. I did not read it; it shows tiny-loop casual games still win awards.

**Common retention clock.** Obbies are judged differently from simulators: players who bounce in session 1 often return days later; a vendor article claims healthy D1 of 15-22% for obbies vs 25-30% for simulators. These are community figures, not Roblox benchmarks **[vendor, unverified]**. Roblox's discovery now scores D1, D2-7 and D8-28 retention **[src: Roblox newsroom 2026-06]**, so track returners, not only first-session clears.

**Scope for a solo dev.** Easiest genre on the list: 1-2 weeks to a playable 20-stage run. Hard part is volume and variety, not code **[rule]**. Procedural/section-based generation (Tower of Hell style) beats hand-building 300 stages.

**Minimum fun version (prototype).** 15 stages in 3 themes; a checkpoint every stage; instant respawn; a per-run timer; one cosmetic trail unlocked at stage 10. Test: do 3 friends beat stage 15 on a phone and say "one more try"? If failure feels unfair, fix jump spacing before adding anything.

## Mass-production
- **Template-ability: very high.** Reusable kit: checkpoint + respawn + timer + leaderboard + stage-module loader + shop/cosmetics + data save. Only stage content and one "rule twist" change per game **[rule]**.
- **Quality floor:** instant, fair respawn; no unclearable jump; checkpoints that cannot be skipped by exploit; a shop that never double-grants. A broken checkpoint or unfair gap kills D1 faster than ugly art **[rule]**.
- **Fast build, solo, with a kit:** about 3-5 days to a playable 15-stage reskin; 1-2 weeks to something worth a thumbnail **[rule, estimate, not measured]**.
- **Trend-driven:** medium. The loop is evergreen; the twist (ball, speed, co-op, meme theme) is what trends. Obby But You Are a Ball spawned follow-ups after one video **[vendor]**.

## Gotchas
- Server-validate checkpoints and finish touches; the client can teleport. See [[networking-and-security]].
- Do not time skill checks on the client alone; a laggy phone makes honest gaps unfair **[rule]**.
- Obbies are the most cloned genre; a plain palette-swap has no hook. A new movement verb, theme, or format (timed run, co-op, elimination) is the hook.
- Too-short stages look like "no content"; too-hard early stages cause D1 loss. Make stage 1-10 clearable by a first-timer.
- Spamming purchase prompts is a known simulator/obby mistake **[src: DevForum beginners guide]**.

## Related
- [[rbx-genre-simulator-collect]] — obby plus a currency loop is how many hybrids are built
- [[rbx-genre-party-social]] — round-based, short-session siblings
- [[monetization-and-retention]] — skip-stage products, ProcessReceipt
- [[ui-and-feel]] — mobile thumb zones for jumps
- [[game-feel]] — coyote time, respawn timing
- [[genre-platformer]] — coyote time, buffering and forgiving movement

## Sources
- Roblox Creator Hub, Design for Roblox: https://create.roblox.com/docs/production/game-design/designing-for-roblox (read 2026-12-03)
- Roblox Creator Hub, Contextual purchases: https://create.roblox.com/docs/production/game-design/contextual-purchases.md (read)
- Roblox Creator Hub, Recommended strategies: https://create.roblox.com/docs/get-started/strategies (read)
- Roblox newsroom, 2026 Innovation Awards: https://about.roblox.com/newsroom/2026/09/2026-roblox-innovation-awards (read)
- Rowatcher, obby renaissance: https://rowatcher.com/news/the-obby-renaissance-how-roblox-s-oldest-genre-keeps-reinventing-itself (read, vendor)
- Rowatcher, simulators vs obbies retention: https://rowatcher.com/news/simulators-and-obbies-need-different-retention-clocks (read, vendor)
- DevForum, simulator beginners guide (2020): https://devforum.roblox.com/t/a-beginners-guide-to-simulators-chapter-1planningmarketing/629733 (read)
- Tower of Hell search results (history, visits vary): search snippets 2026-12-03
