---
description: 'Activities implementation per engine: Roblox (event-driven quest tracker, BadgeService, UTC daily reset), Godot 4 (signals and a Quest resource), Unity 6 (ScriptableObject quest defs and C# events). Read when coding quests, dailies, achievements or minigame hooks.'
tags: [game-logic, activities, roblox, godot, unity]
updated: 2026-12-03
---
# Activities by engine

Design rules: [[gl-activities-design]].

## Recommendations
- One event name per objective; quests subscribe, game code emits.
- Server owns counters (Roblox, any online game). Single-player: the game process owns them.
- Roblox: ProgressKit is shared; the quest list, badge ids and reward numbers are per-game config.

### Roblox
**Kit vs game.** Kit ([[rbx-reusable-game-kit]], shape in [[rbx-quests-and-progression]]): tracker, claim handler, daily reset, badge awarder. Per game: quest table, badge ids, reward amounts, event names. Quality floor: server counters, idempotent claim, UTC reset, `pcall` around BadgeService.

**Key APIs (verified).**
- `BadgeService:AwardBadgeAsync(userId, badgeId)` from a server Script; check `BadgeService:GetBadgeInfoAsync(badgeId).IsEnabled` first; `UserHasBadgeAsync` / `GetUserBadgesAsync` to check ownership ([badges doc](https://create.roblox.com/docs/production/publishing/badges)). 5 free badges per game per 24 hours (GMT), then 100 Robux each.
- `os.time()` for UTC seconds; day number = `os.time() // 86400` ([[rbx-quests-and-progression]]).
- `BindableEvent` or a plain Signal module for the server event bus; `RemoteEvent` only for the client display feed ([[networking-and-security]]).

```luau
--!strict
-- Quests.luau (kit): objectives listen to named events
local Quests = {}
local defs: {[string]: {event: string, target: number, reward: number}} = {}  -- from GameConfig
local state: {[Player]: {[string]: number}} = {}      -- profile.Data.quests

function Quests.emit(player: Player, event: string, amount: number?)
	local s = state[player]; if not s then return end
	for id, d in defs do
		if d.event == event and (s[id] or 0) < d.target then
			s[id] = math.min(d.target, (s[id] or 0) + (amount or 1))
		end
	end
end

function Quests.claim(player: Player, id: string): boolean
	local d, s = defs[id], state[player]
	if not d or not s or (s[id] or 0) < d.target or s[id .. ":claimed"] then return false end
	s[id .. ":claimed"] = d.target      -- flip before paying; no yield between
	Wallet.add(player, "coins", d.reward, "quest:" .. id)
	return true
end
return Quests
```
- Daily reset: store `lastDay` in the profile; on join and on a slow server timer compare to today's UTC day and clear dailies.
- Minigames: reuse the round state machine ([[rbx-round-and-lobby-system]]); award from `onRoundEnd` hook.

**Gotchas.** Connections made in `CharacterAdded` stack on respawn and double-count; connect once per player. `AwardBadgeAsync` can fail or yield: never inside a lock. Studio plays do not need real badges but call can error; wrap in `pcall`. No official retention numbers exist, so do not quote targets.

### Godot 4
**Key classes.** A `QuestDef` custom `Resource` (`class_name`, `@export`), a `Quests` autoload, an `Events` autoload holding signals, `SceneTree.create_timer` for timers ([SceneTree docs](https://docs.godotengine.org/en/stable/classes/class_scenetree.html)), and groups for broadcast.
```gdscript
# events.gd (autoload)
extends Node
signal game_event(name: StringName, amount: int)

# quests.gd (autoload)
extends Node
signal completed(id: StringName)
@export var defs: Array[QuestDef] = []
var progress: Dictionary = {}     # id -> int (saved)

func _ready() -> void:
	Events.game_event.connect(_on_event)

func _on_event(ev: StringName, amount: int) -> void:
	for d: QuestDef in defs:
		if d.event != ev: continue
		var p: int = mini(d.target, int(progress.get(d.id, 0)) + amount)
		progress[d.id] = p
		if p >= d.target: completed.emit(d.id)
```
- Daily reset: `Time.get_unix_time_from_system()` for a day number; ignore local timezone. A single-player offline game cannot defend against clock changes; accept it or store a monotonic "last seen" and refuse to go backward (design choice, [rule]).
- Casino-style roguelite: perks and run objectives fit a `Resource` list per run; reset progress on death.
- Steam achievements are separate from this layer; export notes in [[godot-export-and-steam]].

**Gotchas.** Autoload signal connections survive scene changes; disconnect per-scene listeners on `_exit_tree`. Dictionary keys: `StringName` vs `String` compare equal as keys in practice but JSON gives strings back; normalize on load. A saved id for a removed quest must be dropped, not crash ([[godot-save-systems]]).

### Unity 6
**Key classes.** `QuestDef : ScriptableObject`, a plain C# `QuestService` created at bootstrap, a static or injected `GameEvents` with `event Action<string,int>`, `Time.timeScale` aware timers (use unscaled time for UI timers).
```csharp
[CreateAssetMenu] public class QuestDef : ScriptableObject {
    public string id, eventName; public int target; public int reward;
}
public sealed class QuestService {
    readonly Dictionary<string,int> progress = new();
    public event Action<string> Completed;
    public QuestService(IEnumerable<QuestDef> defs, GameEvents ev) {
        ev.Raised += (name, n) => {
            foreach (var d in defs) {
                if (d.eventName != name) continue;
                var p = Mathf.Min(d.target, progress.GetValueOrDefault(d.id) + n);
                progress[d.id] = p; if (p >= d.target) Completed?.Invoke(d.id);
            }
        };
    }
}
```
- Defs are read-only assets; progress is separate saved data ([[unity-architecture-patterns]]).
- Online: quest counters on the server ([[unity-multiplayer-options]]). Steam achievements through Steamworks.NET or Facepunch ([[unity-build-and-ship]]).

**Gotchas.** Event subscriptions to a long-lived service from a short-lived MonoBehaviour leak: unsubscribe in `OnDisable`/`OnDestroy`. `GetValueOrDefault` is on `Dictionary` via .NET extensions in modern Unity; if a compile error appears use `TryGetValue`.

## Related
- [[gl-activities-design]] — the why and the rules
- [[gl-economy-by-engine]] — wallet call used for payouts
- [[gl-system-and-core-by-engine]] — event bus and autoload setup
- [[gl-save-and-load-by-engine]] — saving progress
- [[gl-inventory-and-storage-by-engine]] — item rewards
- [[rbx-quests-and-progression]] — full Roblox quest kit
- [[rbx-round-and-lobby-system]] — rounds
- [[godot-save-systems]] — Godot save safety
- [[unity-architecture-patterns]] — event channels
- [[rbx-reusable-game-kit]] — the shared Roblox kit this module lives in

## Sources
- Roblox badges: https://create.roblox.com/docs/production/publishing/badges
- Godot SceneTree: https://docs.godotengine.org/en/stable/classes/class_scenetree.html
- Godot Node: https://docs.godotengine.org/en/stable/classes/class_node.html
