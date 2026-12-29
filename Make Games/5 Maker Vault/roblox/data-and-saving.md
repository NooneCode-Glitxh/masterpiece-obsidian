---
description: 'DataStore limits and budgets, ProfileStore session-locking API, retry/UpdateAsync rules; read before touching any player data or saving.'
tags: [roblox]
updated: 2026-12-03
---
# Data and saving

## Recommendations
- Player data: ProfileStore (session-locked), one profile per player keyed by `UserId`, one key per player while it fits in 4 MB. Not DataStore2 (legacy per Roblox docs).
- Never use ProfileStore for global state or leaderboards (it says so itself). Use plain DataStore/OrderedDataStore/MemoryStore for those.
- Keep a server-local copy of `profile.Data` for gameplay; do not hit the DataStore per change.
- Keys: static IDs like `User_{UserId}`, never display names.
- Raw DataStore writes: `UpdateAsync` when the new value depends on the old or several servers can write; `SetAsync` only for create/overwrite-independent.
- Kick the player if the profile fails to load (ProfileStore returns `nil`); never let them play on unsaved defaults.
- Test saves with Studio API access on before shipping any data-touching change; back up before schema changes.

## How-to / examples
Limits (official, per rolling window):
| Item | Limit |
|---|---|
| store name / key name / scope | 50 chars each |
| value | 4,194,304 chars (serialized JSON) |
| metadata | key 50, value 250, 300 total chars |
| per-key throughput | 25 MB/min read, 4 MB/min write (each request rounds up to 1 KB) |
| server budget/min (standard) | read/write/remove `60 + players*40`; list `5 + players*2` |
| ordered store server budget/min | read `60 + players*40`; write/remove `30 + players*5` |
| request queue | 30 per type; overflow dropped (error codes 301-306) |
| storage | 500 MB + 1 MB per lifetime user |

Check budget before a burst: `DataStoreService:GetRequestBudgetForRequestType(Enum.DataStoreRequestType.SetIncrementAsync)`.

ProfileStore flow (shape from the official tutorial; copy exact code from it before use):
```luau
local Store = ProfileStore.New("PlayerStore", TEMPLATE)   -- template deep-copied into new profiles
local profiles: {[Player]: any} = {}

local function onJoin(player: Player)
	local profile = Store:StartSessionAsync(`{player.UserId}`, {
		Cancel = function() return player.Parent ~= Players end,
	})
	if not profile then player:Kick("Data failed to load, rejoin") return end
	profile:AddUserId(player.UserId)      -- GDPR tag
	profile:Reconcile()                   -- fill new template fields into old profiles
	profile.OnSessionEnd:Connect(function()
		profiles[player] = nil
		player:Kick("Session ended, rejoin")
	end)
	if player.Parent == Players then profiles[player] = profile else profile:EndSession() end
end
Players.PlayerRemoving:Connect(function(p) local pr = profiles[p]; if pr then pr:EndSession() end end)
```
- `profile.Data` auto-saves (default AUTO_SAVE_PERIOD 300 s; ProfileService was 30) and saves once more on `EndSession()`.
- `ProfileStore.Mock` = in-memory store for tests; call `:RemoveAsync()` on Mock profiles on live servers after `EndSession`.
- `:MessageAsync(key, msg)` delivers to a profile even offline (gifting). `:GetAsync()` reads without a session (read-only unless `:SetAsync()`, which ends any active session).

Raw DataStore retry rules (official best practices): wrap in `pcall`; exponential backoff + random jitter; cap delay and attempts; do not retry invalid-request errors; process retries in order per key (a stale retry can overwrite a newer write); a failed call may still have succeeded. Stagger periodic saves with a random initial offset. Hot read-mostly keys can be sharded (`Weather_1..3`, pick by JobId hash) - fixes read throttling only.

## Gotchas
- `Steal = true` in `StartSessionAsync` bypasses session locks and can duplicate items. Debugging only.
- `OnSessionEnd` fires on session theft too; do not apply final data changes there, use `OnLastSave(reason)` where reason is "Manual", "External" or "Shutdown". `OnLastSave` may never fire if the server crashes.
- Skipping `Reconcile()` means every new field must be nil-checked.
- `profile:Save()` and `MessageAsync` each cost extra DataStore requests; reserve for critical moments (purchases).
- Old ProfileService may fail to reload profiles once `MessageAsync` has been used on them.
- Throttle error names: `DatastoreThrottled` (whole store) vs `KeyThrottled` (one key). Error 105 = value too large; 301-306 = queue full.
- Studio Run mode uses separate, possibly lower, static limits.
- Use data store versions, not new keys per revision; deleted stores are restorable for 30 days.
- `StartSessionAsync` returns `nil` when `Cancel` returns true (player left) or, rarely, when another server starts a session for the same profile at the same moment; ProfileStore docs say to kick in that case.

## Related
- [[safe-persistence]] — same never-corrupt save rules on desktop
- [[luau-patterns]] — Promise and retry patterns in Luau
- [[scenarios-and-states]] — how save and restore should feel to the player
- [[gl-save-and-load-by-engine]] — ProfileStore next to Godot and Unity saves

## Sources
- https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits
- https://create.roblox.com/docs/cloud-services/data-stores/best-practices
- https://create.roblox.com/docs/reference/engine/classes/DataStoreService
- https://madstudioroblox.github.io/ProfileStore/
- https://madstudioroblox.github.io/ProfileStore/tutorial/
- https://madstudioroblox.github.io/ProfileStore/api/

Related: [[networking-and-security]], [[monetization-and-retention]] (receipt idempotency)
