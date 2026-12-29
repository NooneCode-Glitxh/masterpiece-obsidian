---
description: 'Why players and users keep going: Self-Determination Theory (autonomy, competence, relatedness), Bartle and Quantic Foundry play-style models, intrinsic vs extrinsic reward and the overjustification effect. Read when designing progression, rewards, quests, a loop, or when asking "why would anyone keep playing this".'
tags: [psychology-and-motivation]
updated: 2026-12-03
---
# Player motivation: SDT and play styles

Use this to diagnose a dead loop or to choose what a reward should be. Three needs first, play-style models second, reward trap last.

## How-to / examples

### Self-Determination Theory (Ryan and Deci)
People do things for their own sake when three needs are met (Ryan and Deci 2000, American Psychologist 55(1)):
- **Autonomy**: I chose this; it fits my goals. Game: build choices, optional paths, skippable tutorials, rebindable controls, "do it your way" puzzles. Killer: forced sequences, unskippable cutscenes, fake choices.
- **Competence**: I get better and can see it. Game: clear feedback, difficulty that tracks skill, visible mastery (not just a bigger number). Killer: unexplained deaths, RNG deciding outcomes, difficulty spikes.
- **Relatedness**: I matter to others. Game: co-op, shared goals, being noticed, a place in a community. Killer: anonymous leaderboards with no contact.

Games-specific evidence: Ryan, Rigby and Przybylski (2006, Motivation and Emotion 30) built the PENS scale (Player Experience of Need Satisfaction) and found need satisfaction predicted enjoyment and wanting to play again across several studies. Przybylski, Rigby and Ryan (2010) summarise the model.

Quick audit (5 minutes) for any feature: write one line each - where does the player choose, where do they see themselves improving, who else sees it. A feature with zero of the three is decoration.

### Play-style models (use as lenses, not laws)
- **Bartle (1996)**: achievers, explorers, socializers, killers. Written from MUD experience and never validated as a taxonomy; fine as a prompt for "who is this for".
- **Yee (2006)** factor-analysed MMO players: achievement, social, immersion components. Empirical, but MMO-specific.
- **Quantic Foundry Gamer Motivation Model**: 12 motivations (destruction, excitement, competition, community, challenge, strategy, completion, power, fantasy, story, design, discovery), grouped into 6 clusters (action, social, mastery, achievement, immersion, creativity). Built from large surveys of players; their sample size is quoted differently across their own pages (400,000+ in GDC material, 2 million+ on the FAQ), so quote it as "hundreds of thousands". Cluster names beyond action and social are from memory of their reference sheet - check before citing.
- Use: pick the 2-3 motivations a game is for and cut features serving none. Example, a casino-style game: challenge/strategy (read the odds), fantasy/design (the room, the dealer), completion (collection). It does not need community or destruction.

### Intrinsic vs extrinsic and the overjustification effect
- Deci (1971): paid puzzle-solvers spent less free time on the puzzle once payment stopped than unpaid controls. Lepper, Greene and Nisbett (1973): children who expected a reward for drawing drew less afterwards.
- Deci, Koestner and Ryan (1999) meta-analysis reported expected, tangible, task-contingent rewards undermine intrinsic motivation; verbal praise that is informational can help. Cameron and Pierce argued the effect is smaller and narrow. Treat it as real but conditional: strongest for tasks already interesting, rewards that feel controlling, and children.
- Design rules that follow:
  - Reward the thing the player already likes with feedback (this was good, you improved), not a bribe for doing it.
  - Rewards that unlock new options or expression (cosmetics, new tools, new rooms) support autonomy; rewards that only say "do more" (daily login streaks) are pure extrinsic.
  - For boring tasks (tutorials, chores), extrinsic rewards are fine and can bring people in; then hand off to intrinsic hooks.
  - Reward timing that makes the goal "the prize" ("play 10 matches for a crate") turns the play into labour.

## Gotchas
- Retention numbers from extrinsic hooks (streaks, timers) can look great while the game feels like a job; watch session quality and whether people return without the notification.
- Models are descriptive. Do not label a real person "an achiever" and stop thinking.
- SDT's "competence" is felt skill, not stats. A tiny visible improvement per run (faster clear, cleaner line) beats a big XP bar.
- Overjustification effect sizes vary by study; do not cite it to refuse all rewards.
- Unproven from this session: all SDT/Bartle claims come from the papers' abstracts and secondary pages, not full texts.

## Related
- [[monetization-and-retention]] — Roblox retention loops; test them against the three needs above
- [[reward-schedules-and-gambling-ethics]] — extrinsic reward schedules and where they turn manipulative
- [[game-feel]] — competence is mostly felt through feedback
- [[game-onboarding-and-accessibility]] — autonomy and competence in the first minute
- [[gl-activities-design]] — quests and dailies that feed competence and relatedness

## Sources
- Ryan and Deci 2000, "Self-Determination Theory and the Facilitation of Intrinsic Motivation": https://selfdeterminationtheory.org/SDT/documents/2000_RyanDeci_SDT.pdf (not re-fetched; checked citation only)
- PENS: Ryan, Rigby, Przybylski 2006, Motivation and Emotion 30:344-360
- Overjustification summary: https://en.wikipedia.org/wiki/Overjustification_effect (fetched 2026-12-03); Deci, Koestner, Ryan 1999, Psychological Bulletin 125:627
- Quantic Foundry: https://quanticfoundry.com/ (search results 2026-12-03)
