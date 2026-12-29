---
description: 'Passes vs developer products, a correct ProcessReceipt, paid-random-item odds and PolicyService rules, onboarding/D1/D7 guidance; read before adding any Robux purchase or reward loop.'
tags: [roblox]
updated: 2026-12-03
---
# Monetization and retention

## Recommendations
- Permanent unlock = game pass; repeatable (currency, consumables) = developer product; recurring = subscription.
- Grant developer products only inside `ProcessReceipt` on the server, never from `PromptProductPurchaseFinished`.
- Persist granted receipts (by `PurchaseId`) so a retry never double-grants; the grant function must not yield inside `UpdateAsync`.
- Re-check pass ownership server-side when access matters; if the check errors, deny and retry later.
- Any Robux-funded random reward: show all outcomes with exact percentages summing to 100 before purchase, and gate on PolicyService.
- Neutral purchase copy ("View Item"), never urgency like "BUY BEFORE IT'S GONE!" toward minors.
- Retention: reach the fun within 5 minutes of joining (Roblox onboarding doc), short/mid/long goals visible, tracked by funnel step.

## How-to / examples
ProcessReceipt (one server Script in ServerScriptService; only one script may assign it):
```luau
local handlers: {[number]: (any, Player) -> boolean} = {}
handlers[123123] = function(receipt, player) return Wallet.add(player, 500) end

MarketplaceService.ProcessReceipt = function(receipt)
	local player = Players:GetPlayerByUserId(receipt.PlayerId)
	if not player then return Enum.ProductPurchaseDecision.NotProcessedYet end  -- retried on rejoin
	local h = handlers[receipt.ProductId]
	if not h then return Enum.ProductPurchaseDecision.NotProcessedYet end
	local ok, granted = pcall(h, receipt, player)
	if ok and granted == true then return Enum.ProductPurchaseDecision.PurchaseGranted end
	return Enum.ProductPurchaseDecision.NotProcessedYet
end
```
Dedupe: Roblox sample records `receiptInfo.PurchaseId` via `UpdateAsync` and returns granted if already recorded. Roblox does not keep purchase history for you.

Game pass:
```luau
local ok, owns = pcall(MarketplaceService.UserOwnsGamePassAsync, MarketplaceService, player.UserId, PASS_ID)
-- on PromptGamePassPurchaseFinished(player, passId, purchased): apply the same benefit as on join
```
Free-trial passes: the finished event also fires when a trial starts; before a permanent reward call `GetPassOwnershipAsync` and require `Owned == true` (`Active` also covers trials).

Paid random items (Robux or Robux-bought currency, including keys/spin tickets):
```luau
local info = PolicyService:GetPolicyInfoForPlayerAsync(player)   -- pcall it; client or server
if info.ArePaidRandomItemsRestricted then --[[ hide/block, offer earnable path, fixed order, or direct purchase ]] end
-- info.IsPaidItemTradingAllowed gates trading of paid outcomes
```
Odds shown in the 3D view before purchase; too many outcomes = clickable "Info" or "Details" popup (an (i) icon alone is not enough). Boosters must show numeric effect and update live odds. Once-only outcomes: update remaining odds per user. Rounding needs the disclaimer line.

Onboarding/retention (Roblox docs): teach controls early, teach the core loop, low early XP thresholds, starter items/currency worth enjoying, end onboarding with a payoff moment, A/B tutorial steps with Experiments, tune values live with Configs. D7 = progression system + content variety + balanced pacing. Built-in daily streak/playtime rewards: the Engagement Rewards feature package.

## Gotchas
- `ProcessReceipt` returns `Enum.ProductPurchaseDecision` (`PurchaseGranted`/`NotProcessedYet`); the newer `BindReceiptHandler` returns `Enum.ReceiptDecision` (`Processed`/`NotProcessedYet`). Do not mix.
- A handler returning nothing must not count as granted; check `granted == true` explicitly.
- `NotProcessedYet` makes Roblox retry the receipt next time the user joins.
- Roblox's sample "does not completely mitigate cross-server data failure scenarios"; pair with ProfileStore/session locking ([[data-and-saving]]).
- `PromptProductPurchase` is current (not deprecated; `PromptPremiumPurchase` is). It only works for products that belong to the current game; Studio mocks skip that check.
- Promoted passes on sale must be priced above 49 and below 801 Robux. No official revenue-share percentage appeared on the pages read, so none is given here.
- Price optimization requires the price display script to run on the client; `receiptInfo` still reports the amount actually paid.
- No official D1/D7 benchmark numbers exist on the pages read; do not quote targets.

## Related
- [[game-onboarding-and-accessibility]] — first-minute teaching that drives D1
- [[game-menus-and-hud]] — shop screen layout
- [[reward-schedules-and-gambling-ethics]] — where paid-random odds cross the line
- [[mod-and-game-pages]] — writing the Roblox game page that converts
- [[pricing-and-value-for-makers]] — general value and tier pricing behind pass prices
- [[platform-comparison]] — how Roblox earnings compare to other platforms
- [[gl-economy-by-engine]] — wallet module and ProcessReceipt in code

## Sources
- https://create.roblox.com/docs/production/monetization
- https://create.roblox.com/docs/production/monetization/developer-products
- https://create.roblox.com/docs/production/monetization/game-passes
- https://create.roblox.com/docs/production/monetization/paid-random-items
- https://create.roblox.com/docs/reference/engine/classes/MarketplaceService
- https://create.roblox.com/docs/reference/engine/classes/PolicyService
- https://create.roblox.com/docs/production/game-design/onboarding
- https://create.roblox.com/docs/production/analytics/retention
- Engagement Rewards / analytics get-started: search snippets only (create.roblox.com/docs/resources/feature-packages/engagement-rewards), page not fully read

Related: [[networking-and-security]], [[data-and-saving]], [[ui-and-feel]]
