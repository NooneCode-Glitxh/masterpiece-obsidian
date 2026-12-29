---
description: 'Probability for games and casino mechanics: expected value, house edge, variance, why streaks happen, weighted random, pseudo-random distribution (Dota/WC3), pity timers, seeded RNG. Read before designing odds, perks, loot, crits or any gambling payout.'
tags: [math-for-makers]
updated: 2026-12-03
---
# Probability and expected value

Use when: setting payouts or perk prices, tuning loot or crit chance, a player says "the RNG is rigged", or any "X% chance" appears in a design. For testing odds, simulate (below) instead of trusting mental math.

## Core formulas
```
EV per bet      = sum( probability_i * net_payout_i )        (net = win amount, or -stake on a loss)
House edge      = -EV / stake                                 (positive = house wins on average)
Return to player (RTP) = 1 - house edge
P(at least one in n tries) = 1 - (1 - p)^n                    (NOT n*p)
Expected tries to first success = 1 / p
Std dev of one bet = sqrt( sum( p_i * (payout_i - EV)^2 ) )
Std dev of n bets  = sd * sqrt(n)                             (sums of independent bets)
Spins until luck stops dominating: n ~ (sd / edge)^2          (rule of thumb: one std error equals the edge)
```

Worked, verified by script: American roulette single number pays 35:1 on 38 slots. EV = 35/38 - 37/38 = -0.0526 per 1 staked, edge 5.26%. sd per spin is 5.76 stakes. So n ~ (5.76/0.0526)^2 ~ 12,000 spins before the average result reliably shows the edge. Players at 50 spins see mostly variance. That is why short sessions feel fair or rigged either way.

Published edges worth using as sanity anchors (Wizard of Odds, checked 2026-12-03):
- American roulette (0 and 00): 5.26% on nearly every bet; the 5-number bet (0,00,1,2,3) is 7.89%. European single zero: 2.70%.
- Blackjack, basic strategy, Atlantic City rules: 0.43%. Paying 6:5 instead of 3:2 for blackjack costs the player about 1.39% more. A tiny payout change moves the edge a lot.
- Payouts for roulette: even-money 1:1, dozens 2:1, corner 8:1, split 17:1, straight 35:1. Every bet is "fair odds minus the zeros", which is why edges match.

Design reading for a casino game with perks: a perk that changes a payout or probability changes EV directly. Compute the new EV before shipping it. A perk that nudges edge from -5% to -1% is a huge economy change over thousands of spins even though it feels small.

## Gambler's fallacy and streaks
Independent events have no memory. After 5 reds on a double-zero wheel the next spin is still 18/38. Five reds in a row has chance (18/38)^5 = 2.4%, and in a long session that will happen. Players see streaks as meaningful; true random produces them. If the design needs streak protection, add it deliberately (below) and say so.

## Weighted random (loot tables, perk offers)
```js
// JS: cumulative weights; weights need not sum to 1
function pickWeighted(items, rnd = Math.random) {
  let total = 0; for (const it of items) total += it.w;
  let x = rnd() * total;
  for (const it of items) { if (x < it.w) return it; x -= it.w; }
  return items[items.length - 1]; // float safety net
}
```
```gdscript
# GDScript 4
func pick_weighted(weights: Array[float], rng: RandomNumberGenerator) -> int:
    var x := rng.randf() * weights.reduce(func(a, b): return a + b, 0.0)
    for i in weights.size():
        if x < weights[i]: return i
        x -= weights[i]
    return weights.size() - 1
```
```lua
-- Luau
local function pickWeighted(weights, rng)
  local total = 0 for _, w in weights do total += w end
  local x = rng:NextNumber() * total
  for i, w in weights do if x < w then return i end x -= w end
  return #weights
end
```
Red Blob Games covers this as the "arbitrary shapes" damage table, plus: summing N dice narrows the spread (low variance), one big roll keeps it wide, max-of-two skews high, min-of-two skews low.

## Pseudo-random distribution (PRD, Dota 2 / Warcraft III style)
Instead of a flat p each time, the chance on the n-th attempt since the last success is `P(n) = C * n`, reset to attempt 1 after a success. C is chosen so the long-run rate equals the nominal chance. Result: same average, far fewer long dry streaks and fewer back-to-back procs. Good for crits, dodges, bonus triggers where "feels fair" matters. Wrong for gambling payouts where the independent-event odds are the product.

Constants I computed (bisection on the expected-attempts formula; sim of 1M attempts at 25% gave 24.98%, longest dry run 11):
| Nominal | C |
|---|---|
| 5% | 0.003802 |
| 10% | 0.014746 |
| 20% | 0.055704 |
| 25% | 0.084744 |
| 30% | 0.118949 |
| 50% | 0.302103 |
```js
function makePRD(C, rnd = Math.random) {
  let n = 1;
  return () => { if (rnd() < Math.min(1, C * n)) { n = 1; return true; } n++; return false; };
}
// solve C for any p
function solveC(p) {
  const rate = C => { let surv = 1, E = 0;
    for (let n = 1; ; n++) { const pn = Math.min(1, C * n); E += n * surv * pn; surv *= 1 - pn; if (pn >= 1) break; }
    return 1 / E; };
  let lo = 0, hi = 1; for (let i = 0; i < 60; i++) { const m = (lo + hi) / 2; rate(m) < p ? lo = m : hi = m; }
  return lo;
}
```
The C(25%) = 0.084744 matches the commonly quoted Dota value (0.085).

## Pity timers (gacha style)
Soft pity: after `start` failures, add `step` to the chance each failure; hard pity: guaranteed at `cap`.
```
p(n) = base                               for n < start
p(n) = min(1, base + step * (n - start + 1))   for n >= start;  force success at n = cap
```
Tune by simulating 1M players, then read the median and 99th-percentile tries, not just the mean. State the pity rule to players if real money or trust is involved.

## Seeded RNG
Use a seeded generator for replays, daily seeds, server/client agreement, and reproducible bug reports.
```js
function mulberry32(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0;
  let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
  return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
```
Godot: `var rng := RandomNumberGenerator.new(); rng.seed = 12345`. Roblox: `Random.new(seed)`. C++: `std::mt19937 gen(seed)`, but `std::uniform_*_distribution` output differs between standard libraries, so for cross-platform determinism write the mapping yourself.

## Gotchas
- Any real-money-adjacent or competitive game: roll on the server only. Client-side RNG is editable.
- Modulo bias: `rand() % n` skews low results unless the range divides evenly; use the library's range function.
- Do not reseed every frame or with a coarse clock (two rolls in the same second can match).
- Rolling twice and keeping the better is not 2p; it is `1-(1-p)^2`. Same for "two chances".
- Perk stacking multiplies: `(1+a)(1+b)` is not `1+a+b`. Decide which and test the cap.
- Verify with a Monte Carlo simulation of 1M+ trials before claiming an RTP; one session of play proves nothing (see variance above).

## Related
- [[math-statistics-for-small-data]] — how many samples before a measured rate means anything
- [[math-numerical-gotchas-and-fixed-timestep]] — deterministic seeds across machines
- [[monetization-and-retention]] — pity and reward pacing in Roblox economies
- [[gl-economy-design]] — odds and EV applied to currencies and drops
- [[rbx-genre-fishing-rng-idle]] — RNG-roll games as EV math in action
- [[genre-roguelike]] — weighted random and pity for run rewards
- [[reward-schedules-and-gambling-ethics]] — variable-ratio and near-miss psychology

## Sources
- Wizard of Odds, Roulette and Blackjack pages: https://wizardofodds.com/games/roulette/ , https://wizardofodds.com/games/blackjack/ (checked 2026-12-03)
- Red Blob Games, Probability and damage rolls: https://www.redblobgames.com/articles/probability/damage-rolls.html (checked 2026-12-03)
- PRD mechanic (P(N) = C*N): Dota 2 Wiki, https://dota2.fandom.com/wiki/Pseudo-random_distribution ; Liquipedia https://liquipedia.net/dota2/Random_Number_Generation . Both blocked direct fetch (402/403) on 2026-12-03; mechanic confirmed from search summaries, C table computed and simulated locally.
