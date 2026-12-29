---
description: 'Puzzle games (Baba Is You, Snakebird-style logic puzzles, match and falling-block games): the aha loop, difficulty design, why Steam puzzle is brutally crowded, and a small-scope plan. Read before designing a puzzle game or puzzle layer.'
tags: [game-genres]
updated: 2026-12-03
---
# Puzzle

Tags: **[src]** read, **[snip]** search snippet only, **[rule]** my judgment. Evidence here is thin on sales; strong on design interviews.

## How-to / examples

**Fantasy.** You are clever. A situation looks impossible, then one idea clicks.

**Loop**
- Second: move a piece, see the consequence.
- Minute: try, fail, undo, form a hypothesis.
- Session: solve several levels with a ramp, ending on one that teaches a new twist.
- Long run: a world of levels, secret ones, and optional hard ones.

**Fun levers**
- A rule set small enough to hold in your head but deep in consequence. Baba Is You puts the rules as physical blocks in the world that you can rearrange; later Teikari decided objects should have no default properties [snip: Game Developer, Edge].
- Undo and instant restart so experimentation is cheap [rule].
- Teach by level design, not text: one new idea per level, then combine ideas [rule; Baba/Snakebird style].
- The aha must come from the player. Teikari noted a solo dev becomes blind to difficulty after designing the levels himself, so outside testers are essential [snip: Game Developer].
- Snakebird was named by Teikari as the biggest influence on Baba Is You's design [snip].

**Pacing / math.** Difficulty ramps in steps: teach (trivial), test (needs the idea), twist (idea plus a known one). Aim for most players to clear a level in 1-5 minutes with the hardest in the 15-30 range [rule; tune with playtests]. Hint or skip systems prevent a stuck player churning.

**Onboarding.** The first level should be solvable by experimenting. Show the one verb. No tutorial text for what a level can teach ([[game-onboarding-and-accessibility]]).

**Hits vs flops (evidence)**
- Steam 2025 tag counts: 14 of 4,022 puzzle games reached 1,000 reviews (0.34%), the lowest rate in Zukowski's table (survival craft 20.8%) [src: Zukowski, approximate tags]. Many releases are low-effort and the tag is a catch-all.
- Baba Is You began at the 2017 Nordic Game Jam (theme "Not There"), won Excellence in Design at the 2018 IGF Awards, and released on Steam in 2019 [snip]. A jam prototype with a novel mechanic is a proven path.
- I did not find reliable sales numbers for Baba Is You and do not state any.
- Hit pattern: one fresh mechanic nobody has seen, expressed fully across 100+ levels [rule]. Flop pattern: a known mechanic (match-3, sliding block) with new art [rule].

**Audience / discovery.** Streamers love "I figured it out" moments, which is why a distinct mechanic travels; Steam puzzle fans, mobile casual players for match and word games [rule]. Quantic Foundry's Challenge and Strategy motivations fit [rule].

**Monetization.** Premium for deep puzzlers; ads, hints and energy for mobile casual puzzle [rule; do not invent revenue].

**Solo-dev scope.** Highly solo-friendly: small art, turn-based logic, deterministic. Main cost is level design and testing: expect weeks per 10 good levels [rule, unmeasured]. Use a level editor and a solver to catch broken levels. Save level progress.

**Minimum fun prototype.** One mechanic, 10 levels in a spreadsheet-like format, undo, and 5 outside testers. Watch silently: if no one has an aha in level 5, the mechanic is not deep enough.

**Notable examples (own words).** Baba Is You: rules as pushable word blocks. Snakebird: tight snake-body logic. Tetris-like falling blocks and match-3 as the mass-market forms [rule, recall].

## Gotchas
- A designer cannot judge their own difficulty [snip].
- Solutions that need pixel-hunting or a hidden rule feel unfair, not clever.
- Flooded tag: marketing with a short loop clip of the aha is the whole pitch ([[mod-and-game-pages]] for page copy).

## Related
- [[game-onboarding-and-accessibility]] — teaching without text
- [[scoping-and-mvp-triage]] — prototype one mechanic
- [[iteration-and-feedback-loops]] — outside testers on puzzles
- [[game-ui-by-genre]] — puzzle UI notes
- [[playtesting-for-indies]] — watching testers to see where the aha fails

## Sources
- Baba Is You design (snippets): https://www.gamedeveloper.com/design/designing-i-baba-is-you-i-s-delightfully-innovative-rule-writing-system , https://www.gamedeveloper.com/business/road-to-the-igf-hempuli-oy-s-i-baba-is-you-i- (checked via search only)
- Zukowski 2025: https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/ (checked 2026-12-03)
