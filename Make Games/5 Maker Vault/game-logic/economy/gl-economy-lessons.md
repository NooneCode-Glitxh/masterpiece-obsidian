---
description: 'Lessons from economy and reward bugs: money sources that beat winning, multipliers applied out of scope, readouts that disagree with logic, exact-amount purchases, balance levers, crate odds, idempotent purchases. Read before building currencies, payouts, shops or crates.'
tags: [lessons, game-logic, economy, balance, playtest]
updated: 2026-12-03
---
# Economy lessons

Money and reward bugs from real games and the rules that fixed them.

## Check every time
- **Simulate every money source against the win reward; grinding or dying must never beat winning.** Symptom: a conversion machine returned over 100 %, so the correct play was to run it forever; dying after converting beat a won run. Cause: odds set by hand. Fix: the return cut below 100 %. Check: a balance simulation with the target "winning beats dying"; a test pins the return.
- **A multiplier applies only to what was earned inside its scope; de-duplicate rule lists before applying them.** Symptoms: a conversion function multiplied all gross, including gross carried from a dead run; a permanent rule counted twice, so a payout was doubled and prices were 2.25x. Fix: snapshot the gross at scope entry; de-duplicate the active rule list. Check: a rules probe that fails without the fix.
- **A readout and the logic behind it read the same value.** Symptom: a boss fought on a smaller HP pool than its readout showed. Cause: the boss used a constant, the readout used the encounter data. Fix: both read the same encounter definition. Check: a probe that fails without the fix.
- **A stake costs exactly the stake.** Symptom: betting 40 health took the player down to 40 instead of subtracting 40. Fix: the bet replaces the hand's fixed amount for both sides; a minimum and default stake. Check: a probe that bets N and asserts health drops by exactly N.
- **An exact-amount purchase goes through.** Symptom: a player with exactly 50 could not buy a 50 item but could buy with 51. Likely cause: a strict greater-than at the price. Check: a test per price that buys with exactly that balance.
- **Measure which lever moves an outcome before tuning it.** Doubling a boss dealer's pool barely moved the win rate, because the table minimum against the bankroll is what decides it. Fix: expose the dealer bank as a data lever and run the balance sim across values.
- **A reward check that can be crossed should not need an exact landing.** Symptom: in a full board game nobody bought the key reward. Cause: it sold only on an exact landing. Fix: buy on reach-or-pass above a minimum; full-game sims then bought several each. Check: full-game simulations to game over; single-turn tests hid it.
- **A payout fires on a state change, not on contact.** One obby finish paid three times because Touched repeats while standing on a part (see [[roblox-lessons]]).
- **Upgrades never make one player untouchable.** Fix: small per-tier speed and jump gains, so a maxed survivor is always slower than the chaser. Check: a config test that max-upgrade stats stay under the chaser's floor, so it stays fun for everyone.
- **Crate odds are data and must sum to 100.** The server warns at boot when a box's odds do not sum to 100; rarity is derived from the odds, one source of truth; duplicates refund part of the price and carry the item key so the spinner still lands on the item. Paid randomness keeps the `PolicyService` gate and shows the odds verbatim.
- **Every purchase grants exactly once.** `ProcessReceipt` is idempotent on PurchaseId and returns NotProcessedYet until the profile is loaded.

## Recommendations
- Diminishing returns: no skill or perk should ever reach 100 %; cap everything at about 80 %. A good default is `0.80 x stat/(stat+K)` for every percentage stat, never total.
- With two money systems (for example restricted and normal), restate the economy rule with a worked example before writing docs.
- AI opponents play from a limited bank like the player, with a balance that does not reset each hand, so the dealer cannot just spam money.
- If an item costs health and can kill, a player spamming it without watching health should be punished; add no safety net nobody asked for.
- Do not price abilities the design has not priced; ask instead.
- Cutting a mechanic removes its display too.
- Healing never overheals past the maximum; no banked bonus health.
- Roblox monetization: gear from crates only, upgrades direct-buy, no coins inside crates, zero pay-to-win; prices hard but reachable.
- Balance targets for a roguelite: first win around the fifth or sixth run, no first-run wins; two competing modes close to even.

## Related
- [[gl-economy-design]] — faucets, sinks and pricing design this note adds failures to
- [[gl-economy-by-engine]] — engine recipes for currencies
- [[gl-activities-lessons]] — the games these payouts come from
- [[monetization-and-retention]] — Roblox paid items and passes
- [[genre-casino-gambling-themed]] — casino genre rules
- [[roblox-lessons]] — Touched and receipt traps behind two of these
