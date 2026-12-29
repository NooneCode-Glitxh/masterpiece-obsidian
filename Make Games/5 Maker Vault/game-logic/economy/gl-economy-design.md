---
description: 'Engine-independent economy design: currencies, faucets and sinks, pricing curves, inflation control, premium currency ethics, trading, data shapes, pitfalls and a checklist. Read before adding any currency, shop, price, reward payout or trade.'
tags: [game-logic, economy, design, balance]
updated: 2026-12-03
---
# Economy design (engine-independent)

## Recommendations
- Roblox games are mass-produced: "slop can be allowed in Roblox games, just not like crazy amounts." Economy numbers live in config so a new game is a number pass, but the sink-per-source rule below is the quality floor and is never skipped.
- Server-authoritative: the client never says "give me coins"; it asks and the server decides.
- Saves restore exactly and failures leave data intact (a wallet is the most-complained-about thing to lose).
- In a roguelite, chips are per-run, meta currency is persistent. Keep the two ledgers apart.

## What the system is responsible for
Creating, moving and destroying value, and making sure the three stay roughly balanced over a player's lifetime. It owns: the list of currencies, every faucet (source) and sink, price tables, the wallet API, and the log of every change. It does NOT own item definitions ([[gl-inventory-and-storage-design]]) or progression curves ([[gl-activities-design]]) but it prices both.

## Sub-parts
- **Currencies.** One soft currency (earned constantly), optionally one hard/premium currency (bought or rare), optionally event currencies. [rule] Start with one; add a second only when a sink or sale needs to be walled off from the main economy.
- **Faucets (sources).** Gameplay rewards, timed rewards, onboarding grants, quests, selling items, purchases (IAP). **Sinks.** Shop buys, upgrades, repair, fees, gambling-style spend, cosmetics, rebirth/prestige costs.
- **Pricing curves.** Cost of upgrade n, usually exponential: `cost(n) = base * growth^n`. The incremental-game math (growth around 1.07 to 1.15 per purchase in the Kongregate series) is in [[genre-idle-incremental]]; do not copy numbers without playing them.
- **Inflation.** Faucets outrunning sinks. Passive faucets (offline earnings, auto-collectors) inflate even when nobody plays, so they need their own matching sink.
- **Premium currency and ethics.** Rules below; deeper in [[reward-schedules-and-gambling-ethics]] and [[behavioral-pricing-and-anchoring]].
- **Trading.** Player-to-player value transfer; the biggest dupe and scam surface. See [[gl-inventory-and-storage-design]] for atomic swaps.

## Data shapes
| Data | Owner | Client sees |
|---|---|---|
| `wallet = {soft: int, hard: int, event: int}` | server, saved in the player profile | read-only mirror for UI |
| `PriceTable[sku] = {currency, amount}` | config (shared file, no logic) | yes, for display only |
| `Ledger` entry `{player, flow = source/sink, currency, amount, balanceAfter, reason, sku}` | server, sent to analytics | no |
| `Receipt` / purchase ids | server, saved to dedupe | no |
- Integers only for currency; format big numbers at the UI edge. [rule] Store the integer amount, never a string or float; floats drift on long idle runs.
- One `wallet.add(player, currency, amount, reason)` and one `wallet.spend(...)` function. Every change goes through them so the ledger is complete. [rule]
- `spend` is check-then-deduct in one synchronous step with no yield between (no race on double click).

## Design rules
1. **Plan a sink with every new source.** Roblox's own guide says to plan sinks alongside new sources and to estimate impact with expected value before launch ([Roblox balance doc](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)).
2. **Sources minus sinks should sit near zero.** Roblox's Economy page says exactly this, and to add sinks when the average wallet (especially payers') keeps growing ([economy events](https://create.roblox.com/docs/production/analytics/economy-events)).
3. **Expected value per action.** EV = sum(value x probability). Roblox's worked example: 70% x 10G + 20% x 20G + 10% x 30G = 14G per catch, so 1,000 catches = 14,000G on a normal day. Add the new rare item to the same calculator and compare. See [[math-probability-and-expected-value]].
4. **Events are the usual inflation spike.** Safest tool per Roblox: a unique event currency that only buys from an event shop, leaving the main economy untouched. Elevated sources and sinks should move together during the event.
5. **Sink menu** (Lehdonvirta's GDC 2014 talk catalogs six currency sinks and eleven item sinks; the page gives only the summary, so the list is not reproduced here): consumables, repair/decay, upgrades with rising cost, cosmetics, fees/taxes, prestige resets, limited-time shops. [rule] Prefer sinks the player wants (cosmetics, upgrades) over taxes they resent.
6. **Time-to-first-purchase.** The first meaningful buy should land inside the first session; no official benchmark number exists, so playtest and write the number you measured.
7. **Never sell power you can't balance.** If a purchase breaks the earn curve, the free player's progress feels fake. [rule]

## Premium currency and gambling ethics
- Random outcomes bought with real or premium money: show every outcome with exact odds summing to 100% before purchase and gate on PolicyService on Roblox ([[monetization-and-retention]]).
- Roblox and stores treat paid randomness as gambling-adjacent; casino-themed games use fake chips only ([[genre-casino-gambling-themed]]).
- No fake urgency toward minors. Neutral purchase copy. Spend caps or confirmation on large buys. [rule]
- Pity timers and seeded RNG are fine and fair; document them ([[math-probability-and-expected-value]]).

## Pitfalls and common bugs
- Currency changed from many places, no ledger, so nobody can explain where 10M coins came from.
- Client-reported earn amounts (exploit: fire the "collect" remote with any number).
- Spend that yields between check and deduct, allowing double spend.
- Passive offline income with no cap or matching sink.
- Rounding: selling stacks one at a time vs together gives different totals.
- Price changes shipping without migrating existing offers or open trades.
- Two currencies convertible both ways (an arbitrage loop).
- Trade windows that can be edited after both sides confirm.

## How it plugs into other systems
- Activities pay out through the wallet ([[gl-activities-design]]); the wallet never calls activities back.
- Inventory sells and buys through the same price table ([[gl-inventory-and-storage-design]]).
- Save stores the wallet and receipt ids; load validates ranges ([[gl-save-and-load-design]]).
- Core exposes `Config` for prices and an event bus for "currency changed" ([[gl-system-and-core-design]]).
- Player stats may modify earn rates; keep multipliers in one function ([[gl-player-design]]).

## Checklist
- [ ] Every faucet has a paired sink listed next to it.
- [ ] One wallet module; all changes logged with a reason.
- [ ] Integers; caps on idle accumulation.
- [ ] Prices in config, not code.
- [ ] Paid randomness shows odds; policy gate present.
- [ ] Event currency isolated.
- [ ] Sources-minus-sinks watched from day one.
- [ ] Spend is one synchronous check-and-deduct.

## Related
- [[gl-economy-by-engine]] — how to build this in Roblox, Godot 4 and Unity 6
- [[gl-inventory-and-storage-design]] — items, trades and shops
- [[gl-activities-design]] — what pays out and when
- [[gl-save-and-load-design]] — persisting wallets safely
- [[gl-system-and-core-design]] — config tables and event bus
- [[monetization-and-retention]] — Robux products, receipts, odds display
- [[genre-idle-incremental]] — cost and prestige math
- [[genre-rpg-progression]] — power curves and loot
- [[genre-casino-gambling-themed]] — fake-chip rules
- [[reward-schedules-and-gambling-ethics]] — why variable rewards hook
- [[behavioral-pricing-and-anchoring]] — showing prices
- [[math-probability-and-expected-value]] — EV and pity timers
- [[game-metrics-that-matter]] — what to watch live
- [[rbx-reusable-game-kit]] — shared wallet and receipt kit

## Sources
- Roblox, Balance virtual economies: https://create.roblox.com/docs/production/game-design/balance-virtual-economies
- Roblox, Economy events: https://create.roblox.com/docs/production/analytics/economy-events
- Lehdonvirta, GDC 2014 "Economic Balancing and Improved Monetization Through Clever Sink Design" (summary page only): https://www.gdcvault.com/play/1020524/Economic-Balancing-and-Improved-Monetization
