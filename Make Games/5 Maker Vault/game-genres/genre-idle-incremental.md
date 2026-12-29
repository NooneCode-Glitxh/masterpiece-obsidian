---
description: 'Idle / incremental games: why watching numbers grow is fun, the cost and prestige math (Kongregate series), pacing norms, how they earn and how crowded the Steam tag is. Read before building any clicker, upgrade-tree or prestige loop.'
tags: [game-genres]
updated: 2026-12-03
---
# Idle / incremental games

Tags: **[src]** = read on the page, **[snip]** = search snippet only, **[rule]** = rule of thumb / my judgment.

## How-to / examples

**Fantasy.** You start with a trivial action and end up running something absurdly large; the machine keeps working while you do other things. The pleasure is *watching your own growth curve*, plus the constant "what can I afford next" decision.

**Loop by scale**
- Second: click or collect, see a number tick, a buy button light up.
- Minute: buy the next generator or upgrade; each buy visibly raises income per second.
- Session: hit the wall where growth slows, then prestige (reset for a permanent multiplier) or unlock a new layer.
- Days: return, collect offline gains, push a prestige tier.

**What makes it fun (levers)**
- Exponential cost against polynomial output: costs grow exponentially, output grows linearly or polynomially, so every purchase feels strong early and heavy later [src: Pecorella part I]. Formula `cost_next = cost_base * rate_growth^owned`; AdVenture Capitalist's lemonade stand uses rate_growth 1.07, production_base 1.67/s [src].
- Multiplier thresholds (x2 at 25 and 50 owned in the same example) make bursts of rapid buying [src].
- Always one visible next goal with its cost and gain on the button [rule; see [[game-ui-by-genre]] idle row].
- Prestige gives a reason to replay the same early game faster. Formulas differ: Cookie Clicker uses a cube root of lifetime earnings, AdVenture Capitalist 150*sqrt(lifetime/1e15), Egg, Inc. uses this-run earnings to a 0.14 power [src: Pecorella part III].
- Variety: if the newest generator always dominates, older ones become dead; vary per-generator multipliers so priorities shift [src].

**Pacing norms**
- Doubling prestige currency needs roughly 3-4x the previous lifetime earnings in AdVenture Capitalist, about 8x in Cookie Clicker, about 128x in Egg, Inc. (independent runs) [src]. Pick the multiple on purpose: it sets how long a run lasts.
- Offline progress: Egg, Inc. caps at 2 hours to favor active play; Clicker Heroes has no cap [src]. Offline cap is a monetization and retention lever, not a technicality.
- Bulk-buy cost: `b * r^k * (r^n - 1)/(r - 1)`; max affordable `floor(log_r(c(r-1)/(b*r^k) + 1))` [src]. Ship buy x1/x10/max early.
- Common cost ratios sit around 1.07 to 1.15 per unit owned [rule; only 1.07 is confirmed in the article]. Model it in a spreadsheet first (Pecorella links his sheets at kon.gg/idle-math-spreadsheets [snip]).
- Tune with [[math-probability-and-expected-value]] for any random drops layered on top.

**Onboarding.** First purchase is free or nearly free (the article notes the first stand is free [src]). Reveal systems one at a time: first buy button, then automation, then a second resource, then prestige. Show offline-earnings popup on return.

**Hits vs flops.** Steam is crowded: of 965 idle games released in 2025, 27 reached 1,000 reviews (2.79%) per Zukowski's tag-based count [src]. The hits are the ones with a distinct theme or a genuinely new mechanic layer, not another number-goes-up skin [rule]. Mobile and browser are the genre's historic home (AdVenture Capitalist, Cookie Clicker, Egg, Inc. are all examples cited in the math series [src]).

**Audience and discovery.** Browser portals (Kongregate was the series' home), itch.io, mobile stores, and Steam as a low-price niche [rule]. Players multitask: second monitor, phone. No hard data gathered here on demographic; Quantic Foundry would put it near Completion and Strategy motivations [rule, see [[player-motivation-sdt-and-play-styles]]].

**Monetization norms** [rule unless noted]: premium low price on Steam; free-to-play with ad-watch for a temporary boost, IAP for permanent multipliers or offline cap, time skips. See [[monetization-and-retention]] for Roblox and general retention. Do not tie paid random rewards in without checking [[genre-casino-gambling-themed]].

**Solo-dev scope.** Smallest genre to ship: a single scene, a number formatter, a save file. Real cost is balancing and content layers over weeks. Hard parts: big-number display, offline-time save/restore (use timestamps and clamp), save integrity ([[safe-persistence]] if it applies to your stack).

**Minimum fun prototype.** One resource, three generators with cost growth 1.07-1.15, one multiplier at 25 owned, a bulk-buy button, and a single prestige that gives a flat x2. Test: does a tester say "one more upgrade" past 10 minutes without prompts? If not, the curve is wrong, not the art.

**Notable examples (own words).**
- Cookie Clicker: click a cookie, then buildings; its prestige formula is a cube root of lifetime earnings [src].
- AdVenture Capitalist: businesses as generators, managers that automate them; the article's worked example [src].
- Egg, Inc.: independent runs, 2h offline cap, tiered sub-prestiges [src].
- Realm Grinder, Clicker Heroes: prestige formulas contrasted in Part III [src].

## Gotchas
- Fixed exponential costs make bulk formulas easy, but shifting costs or exponents break them [src].
- Resetting at the same point should pay little or nothing, otherwise players farm resets [src: Realm Grinder behavior].
- Players buy in bulk, roughly tracking optimal play, so do not design around a puzzle of optimal order [src].
- Tiny buy buttons and unformatted numbers kill it; offer K/M/B and scientific.
- Do not invent income figures for ads/IAP; none gathered here.

## Related
- [[math-probability-and-expected-value]] — drop odds and expected value if you add random rewards
- [[monetization-and-retention]] — Roblox shop and retention patterns
- [[game-ui-by-genre]] — idle UI row (buy buttons, number formatting)
- [[scoping-and-mvp-triage]] — keep the first slice to one loop
- [[gl-economy-design]] — faucets, sinks and prestige resets
- [[rbx-genre-fishing-rng-idle]] — Roblox fishing and RNG-roll idle games
- [[rbx-genre-simulator-collect]] — Roblox clicker and pet-collection simulators
- [[math-numerical-gotchas-and-fixed-timestep]] — overflow and float precision for huge numbers

## Sources
- Pecorella, The Math of Idle Games Part I: https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i (checked 2026-12-03)
- Part III (prestige): https://www.gamedeveloper.com/design/the-math-of-idle-games-part-iii (checked 2026-12-03)
- Kongregate original: https://blog.kongregate.com/quest-for-progress-the-math-of-idle-games (snippet only)
- Zukowski, "What the hell happened in 2025": https://howtomarketagame.com/2026/01/27/what-the-hell-happened-in-2025/ (checked 2026-12-03)
