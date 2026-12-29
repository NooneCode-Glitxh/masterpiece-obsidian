---
description: 'How reward timing hooks people (variable ratio, near-misses, losses disguised as wins), what loot-box and gambling research found, and the ethical and platform lines for a casino-themed game and for kids on Roblox. Read before designing any random reward, slot/roulette mechanic, crate, spin or streak.'
tags: [psychology-and-motivation]
updated: 2026-12-03
---
# Reward schedules and gambling ethics

Random rewards are the strongest and most abusable lever in games. Know what they do before using one, and where the lines are.

## How-to / examples

### What the schedules do (operant conditioning, Skinner)
- **Fixed ratio** (every 10th kill): steady work, pause after reward.
- **Variable ratio** (unpredictable wins): high, steady response rates and strong resistance to stopping when rewards end. This is the slot-machine schedule. Natasha Dow Schüll's "Addiction by Design" (2012) documents casinos engineering exactly this.
- **Variable interval** (random timed events): checking behaviour (refresh the feed).
- Practical read: random drops work for engagement because uncertainty itself is motivating. The same property is what makes them a harm vector for vulnerable players.

### Near-misses
- Reid (1986) described the near-miss as a failure that feels almost like a win and sustains play.
- Clark et al. (2009, Neuron 61:481) fMRI: near-misses in a slot-style task activated reward circuitry (ventral striatum, anterior insula) that also responds to wins, and raised the urge to keep playing, but only when the player had control over choosing (small sample, reported at 15 volunteers). Later work (2014 lesion study) tied the effect to the insula.
- Kassinove and Schare (2001) reported persistence peaked at an intermediate near-miss rate (about 30 percent) vs lower/higher; figure from memory, verify before quoting.
- Design consequence: in a casino-style game a near-miss should be honest. Show the real result; do not bias reels/cards to land "one off" more often than chance. Faked near-misses are the clearest line between "a casino game" and "a manipulation engine"; casino regulators restrict them for real machines.

### Losses disguised as wins
- Dixon et al. (2010) on multi-line slots: a spin that returns less than the bet but plays win sounds and lights gets recalled as a win. If you copy slot feel, make a net-loss spin sound and look like a loss. (Citation from memory; verify.)

### Loot boxes and research
- Zendle and Cairns (2018, PLoS ONE) found a correlation between loot-box spend and problem-gambling scores in a large survey (about 7,400 players; r around 0.26, from memory). Correlation only; causal direction is disputed.
- Regulators split: Belgium (2018) ruled paid loot boxes are gambling and the Netherlands moved similarly; the UK Gambling Commission said they are outside the legal definition and the UK government chose industry-led protections (disclosure before download, parental controls) after consultation. Korea's rules pushed Roblox to disclose odds globally (secondary source, June 2026).
- Ratings: ESRB and PEGI carry descriptors for simulated gambling; a casino game with fake-money gambling can raise an age rating or store restriction. Check the store's current rules before launch (not verified this session).

### Roblox rules (checked 2026-12-03, create.roblox.com paid-random-items policy)
- Any random item bought with Robux, directly or via gems/tickets bought with Robux, must show every outcome and its exact odds as percentages totalling 100 before purchase (a bare (i) icon is not enough; a Details popup is).
- Luck boosts must explain their numeric effect and update displayed odds live. Items that can only be won once need dynamic odds for that user.
- If `PolicyService:GetPolicyInfoForPlayerAsync()` returns `ArePaidRandomItemsRestricted`, that user must not use paid random generators. Offer a free path, a fixed non-random item, or direct purchase priced at expected value.
- Resulting items bought through paid random mechanics cannot be traded or sold for value by ineligible users.
- Earned-in-gameplay random rewards with no Robux/currency cost need no odds display.
- Roblox also has separate Community Standards on gambling content; read the current text before shipping any casino mechanic there.

### Ethical lines to hold
- No real-money or Robux gambling for kids; no random paid items without odds shown and live.
- No fake scarcity timers, no confirmshaming, no "your streak will die" guilt for a children's audience.
- Cap and surface: session timers or play-time stats are cheap and make the product defensible.
- Pity timers and guaranteed rewards are honest only if disclosed.
- Casino theme is fine as a fantasy and puzzle (reading odds, risk management); it becomes a problem when the loop is built to extract money or compulsive play from the player.

## Gotchas
- "Everyone does it" is not a defence for a kids' platform; Roblox enforces by policy and regional restriction.
- Play-money casino games can still train gambling habits; the research on social casino games is thin, so say "unknown" not "safe".
- Odds you display must be the odds you run. Add a test that simulates 1 million rolls and compares to the displayed table.
- Variable rewards in a non-money game (rare drop, surprise cosmetic) are a normal part of design; the problem is paid + hidden odds + vulnerable audience.

## Related
- [[player-motivation-sdt-and-play-styles]] — what rewards should support instead
- [[monetization-and-retention]] — the Roblox economy side
- [[behavioral-pricing-and-anchoring]] — price framing for passes and crates
- [[game-feel]] — win/lose juice that stays honest
- [[math-probability-and-expected-value]] — EV and house-edge math behind the schedules
- [[rbx-genre-fishing-rng-idle]] — RNG-roll games as live examples

## Sources
- Roblox paid random items policy: https://create.roblox.com/docs/en-us/production/monetization/paid-random-items (fetched 2026-12-03)
- Clark et al. 2009, Neuron: https://pmc.ncbi.nlm.nih.gov/articles/PMC2658737 (search result 2026-12-03)
- UK Gambling Commission / government position: https://www.pcgamer.com/uk-gambling-commission-restates-that-loot-boxes-are-not-gambling (search result 2026-12-03)
- Korea/Roblox: https://www.techtimes.com/articles/319148/20260626/koreas-loot-box-rules-push-roblox-disclose-item-odds-worldwide.htm (secondary)
- Zendle and Cairns 2018, Dixon et al. 2010, Kassinove and Schare 2001, Schüll 2012: cited from memory, not re-fetched
