---
description: 'Roguelikes and roguelites (action runs, deckbuilders, survivors-likes): the run loop, what makes builds addictive, Peglin / Vampire Survivors / Megabonk / Hades evidence, pricing and solo scope. Read before designing a run-based game or choosing a first solo project.'
tags: [game-genres]
updated: 2026-12-03
---
# Genre: roguelike / roguelite (action, deckbuilder, survivors-like)

Tags: **[src]** = page I fetched; **[snip]** = search summary only; **[rule]** = my judgment, unsourced.

## How-to / examples

### Fantasy and loop
- Fantasy: "this run I get to become something absurd", then lose it and try a different absurd thing.
- Second: moment-to-moment action or a card/choice. Minute: a room or wave, then a pick (upgrade, relic, card). Session: 3-10 runs, 15-45 min each; the meta layer (unlocks, permanent upgrades) is why run 6 differs from run 1 **[rule]**.
- Strict "roguelike" = permadeath, no persistence. "Roguelite" = permanent progression between runs. Hades' Kasavin argued his game fits roguelite better **[snip]**. Most commercial hits are lite.

### What makes it fun (levers)
- **Build synergy**: picks combine into something broken. The designer's job is to make combos discoverable but not obvious.
- **Run-to-run variety** from random content, with decisions mattering more than luck. Slay the Spire shows enemy intent and exact damage so randomness sits in your draw, not in hidden enemy behavior **[snip; see [[game-ui-by-genre]]]**.
- **Failure that teaches and pays.** Hades chose the genre for replayability and made story reward dying: knowledge from failed runs is core to the narrative **[snip: Kasavin, GDC podcast / Game Developer]**.
- **Short sessions, huge feel.** Vampire Survivors' creator says he thought nobody would play over two hours, and notes short games rule **[snip: GamesRadar headline]**. Survivors-likes remove aiming: movement is the only input, so the fun is picks and screen spectacle.
- Feedback and numbers popping: [[game-feel]]. Reward pacing ethics: [[reward-schedules-and-gambling-ethics]].

### Difficulty and onboarding
- First run must be winnable-ish or at least show a power spike inside 5 minutes **[rule]**.
- Hades made a hard genre approachable with a God Mode that adds resistance per death **[snip: Vice headline "made a genre known for being impossibly hard accessible"]**.
- Persistent unlocks double as the tutorial: new options appear gradually so the first run is not 40 choices.

### Hits vs flops
- **Early access as design tool**: Hades spent about two years in Early Access, building with community feedback; Kasavin credits it for the scope it reached **[snip]**.
- **Peglin** (pachinko x roguelite): Steam page two years before launch, demo kept public through launch, online festivals and streamers; week one 80,204 units, ~$1.05M gross before Steam's cut at $19.99 less 10% launch discount; wishlists ~76k on launch day; press and ~1,100 Twitter followers mattered little; ~a dozen publisher rejections first; median demo playtime 67 min vs 25 min dev-survey median **[src: howtomarketagame]**.
- **Vampire Survivors**: began 2020 in Phaser while unemployed; about GBP 1,100 spent on assets; itch.io early access 17 Dec 2021, Steam Jan 2022; YouTubers drove the jump; price under 5 EUR at the time **[snip: Wikipedia, PC Gamer, Game Developer]**.
- **Megabonk**: solo, 3D survivors-like, launched 18 Sep 2025, about 1M copies in two weeks, peak ~117k concurrent, intro price $5.49 then about $9.99 **[snip: Notebookcheck, ComicBook]**. Outlet income estimates are guesses, ignore.
- Flop pattern **[rule]**: a roguelite whose first 10 minutes look like twenty others and offers no hook sentence (Peglin = "Peggle meets Slay the Spire").

### Audience and discovery
- Zukowski's VGI-based data (indie, 2019 to Apr 2022): Roguelike Deckbuilder was the top tag by median sales, only 99 such games in three years, audience "insatiable", fans try many games in the genre **[src: howtomarketagame 2022]**. Re-check: that was 2022, and more games have shipped since.
- Discovery: Steam tag + "X meets Y" capsule, demo in Next Fest, streamer-friendly runs (clips of broken builds), YouTube. See [[short-form-video]], [[creator-outreach]].
- Motivation fit: Power/Completion/Strategy players; see [[player-motivation-sdt-and-play-styles]].

### Monetization
- Premium. Survivors-likes sit at about $5-$10; deckbuilders and bigger action roguelites $15-$30 (Peglin $19.99 in EA; Hades 2 and Hades higher) **[snip, check current store]**.
- DLC = new characters/modes; cosmetics are rare. F2P mobile roguelites exist but add gacha ethics problems.

### Solo-dev scope
- **Best solo genre** on this list: content is systems + data, art can be tiny, replayability stretches content **[rule]**. Survivors-like: 2-4 months to a fun slice; deckbuilder: needs balance and many cards (number crunch heavy); action roguelite (Hades-like): large.
- Web/Roblox fit: a survivors-like runs in a browser easily; co-op variants need [[small-multiplayer-netcode]].

### Minimum fun prototype
One arena, one character that auto-attacks, enemies spawning in waves, XP gem pickup, a 3-choice level-up with 6 upgrades that can combine, a 10-minute timer, restart in one key. Test: do you say "one more run" after run 3? If upgrades do not change how you play, redesign picks before adding content.

### Examples (own words)
- **Slay the Spire**: deckbuilder where the enemy telegraphs its next hit, so every turn is a puzzle.
- **Hades**: fast action runs where each death advances relationships and story.
- **Vampire Survivors**: you only move; weapons fire themselves and the screen fills with effects.
- **Peglin**: drop orbs into a peg board to damage enemies; upgrades alter the physics.
- **Crypt of the NecroDancer**: see [[genre-rhythm]].

## Gotchas
- Seeds, save-on-quit mid-run and crash recovery are easy to skip and painful to lose (safe saves: [[safe-persistence]]).
- Meta-progression that makes the game trivial after 10 hours; cap or sideline it.
- Balance by playing: one broken combo is the game's marketing and its death.
- Numbers get huge; show K/M/B formatting (see idle tips in [[game-ui-by-genre]]).

## Related
- [[game-ui-by-genre]] — run-state HUD and intent display
- [[reward-schedules-and-gambling-ethics]] — drop rates and loot-box lines
- [[scoping-and-mvp-triage]] — slice a run-based game
- [[finishing-solo-projects]] — why this genre suits finishing
- [[genre-rhythm]] — NecroDancer hybrid
- [[math-probability-and-expected-value]] — weighted drops, pity and run variance
- [[math-noise-and-procedural-generation]] — procedural maps for run variety

## Sources
- Zukowski, Peglin case https://howtomarketagame.com/2022/05/04/how-peglin-made-1049413-in-1-week/ (fetched 2026-12-03)
- Zukowski, genres 2022 https://howtomarketagame.com/2022/04/18/what-genres-are-popular-on-steam-in-2022/ (fetched 2026-12-03)
- PC Gamer, Vampire Survivors creator https://pcgamer.com/vampire-survivors-creator-didnt-have-a-vision-when-he-started-making-the-game-that-allowed-him-to-quit-his-job (search summary)
- Wikipedia, Vampire Survivors https://en.wikipedia.org/wiki/Vampire_Survivors (search summary)
- GDC podcast with Greg Kasavin https://gdconf.com/news/roguelikes-and-narrative-design-hades-creative-director-greg-kasavin-gdc-podcast-ep-16 (search summary)
- PC Gamer, Hades early access https://www.pcgamer.com/a-journey-through-early-access-helped-make-hades-a-masterpiece (search summary)
- Notebookcheck, Megabonk https://www.notebookcheck.net/Vampire-Survivors-esque-indie-reverse-bullet-hell-game-Megabonk-sells-1-million-copies-in-just-two-weeks.1132354.0.html (search summary, 2026-12-03)
