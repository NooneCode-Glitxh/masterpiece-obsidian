---
description: 'Economy implementation per engine: Roblox (wallet module, ProcessReceipt, AnalyticsService economy events), Godot 4 (autoload wallet, signals, Resource price tables), Unity 6 (service class, ScriptableObject prices, events). Read when coding a wallet, shop or payout.'
tags: [game-logic, economy, roblox, godot, unity]
updated: 2026-12-03
---
# Economy by engine

Design rules first: [[gl-economy-design]]. This note is the how.

## Recommendations
- Server (or the single game process) is the only writer of balances. Clients display.
- One `add` and one `spend` function, no direct field writes.
- Roblox: wallet, receipts and economy analytics are shared kit; prices, currency names and sinks are per game.

### Roblox
**Kit vs game.** Kit ([[rbx-reusable-game-kit]]): `Wallet.luau` (add/spend/get, ledger hook), `Receipts.luau`, `Analytics.luau`. Per game: `GameConfig.economy` (currency names, price table, faucet rates, event shop). Quality floor: server-side spend, saved receipts, a sink for every source, one `LogEconomyEvent` per change.

**Key APIs (verified in docs).**
- `AnalyticsService:LogEconomyEvent(player, flowType, currencyType, amount, endingBalance, transactionType, itemSku, customFields)`; `Enum.AnalyticsEconomyFlowType.Source/Sink`; amount always positive (dashboard shows sinks negative); server only, published games only, up to five currencies on the dashboard.
- `MarketplaceService.ProcessReceipt`, `UserOwnsGamePassAsync`, and PolicyService for paid random items: all in [[monetization-and-retention]].
- Persistence of the wallet: ProfileStore profile `Data` ([[data-and-saving]]).

```luau
--!strict
-- Wallet.luau (kit). Config comes in from the game.
local Analytics = game:GetService("AnalyticsService")
local Wallet = {}
local balances: {[Player]: {[string]: number}} = {}   -- points at profile.Data.wallet

function Wallet.bind(player: Player, data: {[string]: number}) balances[player] = data end

local function log(p: Player, flow: Enum.AnalyticsEconomyFlowType, cur: string, amt: number, why: string, sku: string?)
	pcall(Analytics.LogEconomyEvent, Analytics, p, flow, cur, amt, balances[p][cur], why, sku)
end

function Wallet.add(p: Player, cur: string, amt: number, why: string): boolean
	local w = balances[p]; if not w or amt <= 0 then return false end
	w[cur] += amt
	log(p, Enum.AnalyticsEconomyFlowType.Source, cur, amt, why)
	return true
end

function Wallet.spend(p: Player, cur: string, amt: number, why: string, sku: string?): boolean
	local w = balances[p]
	if not w or amt <= 0 or w[cur] < amt then return false end  -- check and deduct, no yield between
	w[cur] -= amt
	log(p, Enum.AnalyticsEconomyFlowType.Sink, cur, amt, why, sku)
	return true
end
return Wallet
```
- UI: replicate with an Attribute or a leaderstats-style value for display only; never read it back as truth. (Attributes replicate to clients; confirm in current docs: unverified detail.)
- A "buy" remote takes only `sku`; the server looks up the price in config ([[networking-and-security]]).

**Gotchas.** A `ProcessReceipt` handler must not yield inside `UpdateAsync`; dedupe by `PurchaseId`. Do not log economy events from Studio and expect them (published only). Big idle numbers: cap before 2^53 or store as mantissa/exponent. Trades: [[rbx-inventory-pets-and-items]].

### Godot 4
**Key classes.** Autoload `Wallet` (Node), signals, a `PriceTable` custom `Resource` (`class_name`, `@export`) saved as `.tres` ([Resources doc](https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html)).
```gdscript
# wallet.gd (autoload)
extends Node
signal changed(currency: StringName, balance: int)
var _bal: Dictionary = {}          # StringName -> int

func add(cur: StringName, amt: int, why: String) -> void:
	if amt <= 0: return
	_bal[cur] = int(_bal.get(cur, 0)) + amt
	changed.emit(cur, _bal[cur])
	Log.econ("source", cur, amt, why)   # own logger autoload

func spend(cur: StringName, amt: int, why: String) -> bool:
	if amt <= 0 or int(_bal.get(cur, 0)) < amt: return false
	_bal[cur] -= amt
	changed.emit(cur, _bal[cur])
	return true
```
- Prices: `@export var items: Array[PriceEntry]` on a `PriceTable` resource; edit in the Inspector, designers never touch code. A loaded resource is cached and shared, so do not mutate it at runtime; copy with `duplicate()` ([[godot-project-architecture]]).
- Save the dictionary through the versioned atomic path in [[godot-save-systems]]. JSON has no int/float distinction on parse: cast with `int()` on load (known JSON behavior; verify on your version).
- Casino-style roguelite: run chips live in the run node, meta currency in the autoload; reset only the run ledger on death.

**Gotchas.** Autoloads must not be freed at runtime (docs). Signals fire synchronously, so a UI handler that spends currency re-enters `spend`; guard with a busy flag. Never put more than a few signals per currency; one `changed` is enough.

### Unity 6
**Key classes.** A plain C# `Wallet` service created by a bootstrap scene ([[unity-architecture-patterns]]); prices as a `ScriptableObject` (`[CreateAssetMenu]`); change notification by C# `event Action<string,int>`.
```csharp
public sealed class Wallet {
    readonly Dictionary<string,int> bal = new();
    public event Action<string,int> Changed;
    public bool Spend(string cur, int amt, string why) {
        if (amt <= 0 || !bal.TryGetValue(cur, out var b) || b < amt) return false;
        bal[cur] = b - amt; Changed?.Invoke(cur, bal[cur]); return true;
    }
    public void Add(string cur, int amt, string why) {
        if (amt <= 0) return;
        bal[cur] = (bal.TryGetValue(cur, out var b) ? b : 0) + amt;
        Changed?.Invoke(cur, bal[cur]);
    }
}
[CreateAssetMenu] public class PriceTable : ScriptableObject { public PriceEntry[] items; }
```
- ScriptableObject data is shared; runtime edits to the asset persist in the Editor but not in a build, which hides bugs. Treat price tables as read-only ([Unity docs](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/scriptableobject)).
- Unity Gaming Services has Economy and Remote Config products (names from memory, unverified; check before depending on them).
- Online game: keep the wallet on a dedicated server or backend; a client-held balance is cheat-prone ([[unity-multiplayer-options]]).

**Gotchas.** Domain reload off in Enter Play Mode keeps static state between runs; reset wallet statics explicitly. `int` overflow wraps silently; use `checked` or `long` for idle games.

## Related
- [[gl-economy-design]] — the rules these snippets follow
- [[gl-inventory-and-storage-design]] — price lookups for items
- [[gl-save-and-load-by-engine]] — persisting the balance dictionary
- [[gl-system-and-core-by-engine]] — autoload, bootstrap, event bus wiring
- [[gl-activities-by-engine]] — payout call sites
- [[rbx-reusable-game-kit]] — shared Wallet and Receipts modules
- [[monetization-and-retention]] — receipts and passes
- [[godot-save-systems]] — safe wallet saves in Godot
- [[unity-architecture-patterns]] — bootstrap and SO data

## Sources
- Roblox Economy events: https://create.roblox.com/docs/production/analytics/economy-events
- Godot Resources: https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html
- Godot Singletons (Autoload): https://docs.godotengine.org/en/stable/tutorials/scripting/singletons_autoload.html
- Unity ScriptableObject: https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/scriptableobject
