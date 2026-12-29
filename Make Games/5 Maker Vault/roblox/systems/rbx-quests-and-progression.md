---
description: 'Quest definitions and event-driven progress, XP/level curve, daily reward streaks with UTC day math, BadgeService awarding; ProgressKit shape with config at the top. Read before adding quests, levels, daily rewards or badges.'
tags: [roblox, systems]
updated: 2026-12-03
---
# Quests and progression

## Recommendations
- Kit module `ProgressKit` (server): a quest/level/daily config table in, one `report(player, eventName, amount)` call from game code, signals out. No game-specific event names inside the kit.
- Progress is event-driven. Game systems call `report(player, "kill", 1)`; the kit matches that against active quests. No polling loops.
- Static quest definitions live in a shared ModuleScript; saved data holds `{[questId]: {progress, claimed}}` only.
- The server grants rewards. Claiming is a remote with the quest id; the server checks progress and `claimed`, flips `claimed`, grants, in one block.
- Time-based rewards use server `os.time()` (UTC seconds since epoch), never client time.

## How-to / examples
Data and config shapes:
```luau
--!strict
export type QuestDef = { id: string, event: string, goal: number, reward: {[string]: number}, repeatable: boolean? }
export type QuestState = { progress: number, claimed: boolean }
export type Config = {
	maxActiveQuests: number,
	xpBase: number, xpExponent: number, maxLevel: number,
	dailyResetHourUtc: number, dailyRewards: {{[string]: number}},   -- reward per streak day, last repeats
	streakGraceDays: number,
}
export type ProgressData = { quests: {[string]: QuestState}, xp: number, level: number, lastDailyDay: number, streak: number }
```
Event-driven progress:
```luau
--!strict
local ProgressKit = {}
local defs: {[string]: {QuestDef}} = {}     -- event name -> quests listening
function ProgressKit.register(list: {QuestDef})
	for _, q in list do
		defs[q.event] = defs[q.event] or {}
		table.insert(defs[q.event], q)
	end
end
function ProgressKit.report(data: ProgressData, event: string, amount: number, onComplete: (QuestDef) -> ())
	for _, q in defs[event] or {} do
		local st = data.quests[q.id]
		if st and not st.claimed and st.progress < q.goal then
			st.progress = math.min(q.goal, st.progress + amount)
			if st.progress >= q.goal then onComplete(q) end
		end
	end
end
function ProgressKit.claim(data: ProgressData, id: string, grant: ({[string]: number}) -> ()): boolean
	local st = data.quests[id]
	local def
	for _, list in defs do for _, q in list do if q.id == id then def = q end end end
	if not st or not def or st.claimed or st.progress < def.goal then return false end
	st.claimed = true            -- flip first, then grant, no yield in between
	grant(def.reward)
	return true
end
return ProgressKit
```
XP curve (a design pattern, tune by playtest and with [[game-feel]]-style pacing review; numbers are placeholders, not from a source):
```luau
--!strict
local function xpForLevel(level: number, base: number, exponent: number): number   -- xp needed to go level -> level+1
	return math.floor(base * level ^ exponent)
end
-- base 100, exponent 1.5: L1->2 = 100, L5->6 = 1118, L10->11 = 3162, L20->21 = 8944
local function addXp(d: ProgressData, amount: number, cfg: Config)
	d.xp += amount
	while d.level < cfg.maxLevel and d.xp >= xpForLevel(d.level, cfg.xpBase, cfg.xpExponent) do
		d.xp -= xpForLevel(d.level, cfg.xpBase, cfg.xpExponent)
		d.level += 1
	end
end
```
Exponent near 1.0 = flat grind, 1.5 = steady slow-down, 2.0 = steep. Cap at `maxLevel` and decide what XP does after it.

Daily reward with streak (day index in UTC):
```luau
--!strict
local function dayIndex(offsetHours: number): number
	return math.floor((os.time() - offsetHours * 3600) / 86400)   -- reset at offsetHours UTC
end
local function claimDaily(d: ProgressData, cfg: Config): number?   -- returns streak day or nil if not ready
	local today = dayIndex(cfg.dailyResetHourUtc)
	if d.lastDailyDay == today then return nil end
	if today - d.lastDailyDay > 1 + cfg.streakGraceDays then d.streak = 0 end
	d.streak += 1
	d.lastDailyDay = today
	return d.streak
end
```
Reward = `cfg.dailyRewards[math.min(streak, #cfg.dailyRewards)]`. Everything above runs in memory on the loaded profile, so the claim and the stamp change atomically for that save. Show a countdown on the client from `os.time()` sent once at join plus `os.clock()` deltas.

Badges (server only, docs confirm):
```luau
--!strict
local BadgeService = game:GetService("BadgeService")
local function awardOnce(userId: number, badgeId: number)
	local okInfo, info = pcall(BadgeService.GetBadgeInfoAsync, BadgeService, badgeId)
	if not okInfo or not info.IsEnabled then return end                 -- disabled badges cannot be earned
	local okHas, has = pcall(BadgeService.UserHasBadgeAsync, BadgeService, userId, badgeId)
	if okHas and not has then pcall(BadgeService.AwardBadgeAsync, BadgeService, userId, badgeId) end
end
```
Signatures: `AwardBadgeAsync(userId, badgeId): boolean`, `UserHasBadgeAsync(userId, badgeId): boolean`, `GetBadgeInfoAsync(badgeId): Dictionary`, `GetUserBadgesAsync(userId, badgeIds)`. `AwardBadge` and `UserHasBadge` are deprecated. Each experience gets 5 free badges per 24 hours (GMT); more cost 100 Robux each. Badge ids are per game: they belong in the game's config, not the kit.

Funnel hooks: each level-up and first-quest completion should call `AnalyticsService:LogProgressionEvent` or `LogOnboardingFunnelStepEvent` (signatures in [[rbx-reusable-game-kit]]) so retention is visible.

## Gotchas
- `os.time()` is whole seconds in UTC; "midnight" for a player in another time zone is not UTC midnight. State the reset time in the UI. A client-time reset is exploitable by changing the PC clock.
- Never let two systems both flip `claimed`. `claim` is the only writer.
- Reward on completion vs on claim: auto-granting skips a retention moment but avoids lost rewards when inventory is full; pick per game and be consistent.
- Repeatable quests: reset `progress` and `claimed` on a schedule you control, not on join, or relogging farms resets.
- Streak penalties that wipe long streaks drive churn and feel punishing; the grace days config exists for that reason.
- Variable rewards tied to Robux purchases fall under the paid-random rules in [[monetization-and-retention]].

## Related
- [[rbx-inventory-pets-and-items]] — `grant` callback target for rewards
- [[rbx-round-and-lobby-system]] — rounds report wins and participation as events
- [[monetization-and-retention]] — onboarding, D1/D7 and analytics framing
- [[reward-schedules-and-gambling-ethics]] — streak and reward design limits
- [[data-and-saving]] — where `ProgressData` lives
- [[gl-activities-by-engine]] — quest tracker and daily reset across engines

## Sources (checked 2026-12-03)
- https://create.roblox.com/docs/production/publishing/badges
- https://create.roblox.com/docs/reference/engine/classes/BadgeService
- https://create.roblox.com/docs/reference/engine/classes/AnalyticsService
