---
description: 'Server-side round state machine (waiting, intermission, playing, ending), team assignment, late joiners, win conditions, plus TeleportService reserved servers and a MemoryStore queue for matchmaking; read before building any round-based or multi-place game.'
tags: [roblox, systems]
updated: 2026-12-03
---
# Round and lobby system

## Recommendations
- One kit module (`RoundManager`) on the server owns the state; config table at the top, per-game behaviour injected as hooks, no game-specific names. Clients only read it (attributes) and send intents ("ready", "leave queue").
- States are a string-literal union, not booleans. Every transition goes through one `setState` function so UI, music and cleanup hook in one place.
- Snapshot participants when the round starts. Do not re-read `Players:GetPlayers()` mid-round for win checks; late joiners are spectators until the next round.
- Replicate state with attributes plus an absolute end time from `workspace:GetServerTimeNow()`, not a per-second remote. Clients count down locally, so no per-second traffic.
- Own the spawn: `Players.CharacterAutoLoads = false`, load characters yourself when a round or lobby wants them.
- Cross-place or cross-server play: reserved server per match, `TeleportAsync` inside `pcall` with retries, matchmaking through a MemoryStore queue.

## How-to / examples
Kit module: `RoundManager` (ServerScriptService or a Wally server package). Config at the top, behaviour injected through hooks, no game names inside:
```luau
--!strict
local Players = game:GetService("Players")

export type State = "Waiting" | "Intermission" | "Playing" | "Ending"
export type Config = {
	minPlayers: number,
	intermission: number,
	roundLength: number,
	endingLength: number,
	stateAttribute: string,      -- attribute names clients read
	endsAtAttribute: string,
}
export type Hooks = {
	onRoundStart: ({Player}) -> (),                 -- pick map, assign teams, spawn
	isRoundOver: ({[Player]: boolean}) -> boolean,   -- win condition; game supplies it
	onRoundEnd: ({[Player]: boolean}) -> (),         -- rewards, cleanup
}

local DEFAULTS: Config = {
	minPlayers = 2, intermission = 15, roundLength = 120, endingLength = 8,
	stateAttribute = "RoundState", endsAtAttribute = "RoundEndsAt",
}

local RoundManager = {}
RoundManager.__index = RoundManager

function RoundManager.new(overrides: {[string]: any}?, hooks: Hooks)
	local cfg = table.clone(DEFAULTS) :: any
	for k, v in overrides or {} do cfg[k] = v end
	return setmetatable({ cfg = cfg :: Config, hooks = hooks, participants = {} :: {[Player]: boolean} }, RoundManager)
end

function RoundManager:_set(s: State, duration: number?)
	workspace:SetAttribute(self.cfg.stateAttribute, s)
	workspace:SetAttribute(self.cfg.endsAtAttribute, if duration then workspace:GetServerTimeNow() + duration else 0)
end

function RoundManager:removeParticipant(p: Player)   -- call from PlayerRemoving and on death
	self.participants[p] = nil
end

function RoundManager:run()   -- call once, in its own thread (task.spawn)
	local cfg = self.cfg
	Players.CharacterAutoLoads = false
	while true do
		self:_set("Waiting")
		while #Players:GetPlayers() < cfg.minPlayers do task.wait(1) end
		self:_set("Intermission", cfg.intermission)
		task.wait(cfg.intermission)
		if #Players:GetPlayers() < cfg.minPlayers then continue end   -- people left: back to Waiting

		table.clear(self.participants)
		for _, p in Players:GetPlayers() do self.participants[p] = true end   -- snapshot; late joiners wait
		self.hooks.onRoundStart(Players:GetPlayers())

		self:_set("Playing", cfg.roundLength)
		local deadline = os.clock() + cfg.roundLength
		while os.clock() < deadline and not self.hooks.isRoundOver(self.participants) do task.wait(0.25) end

		self:_set("Ending", cfg.endingLength)
		self.hooks.onRoundEnd(self.participants)
		task.wait(cfg.endingLength)
	end
end

return RoundManager
```
Per game you write only the three hooks (and spawn logic inside `onRoundStart`, for example `p:LoadCharacterAsync()`); the state loop, attributes and timings stay shared. Not compiled in Studio; run it under `--!strict` in Luau LSP before first use.

- `Player:LoadCharacterAsync()` is what the Players class sample calls when `CharacterAutoLoads` is false. The older `Player:LoadCharacter()` is still widely used; check the Player reference for which you target.
- Players who leave mid-round: connect `Players.PlayerRemoving` to `kit:removeParticipant(p)`; the loop re-checks `isRoundOver` every 0.25 s. Players who die: handle `Humanoid.Died` per participant (connect when you spawn them, disconnect at round end; see Trove in [[luau-patterns]]).

Late joiners: read `workspace:GetAttribute("RoundState")` on join. If `Playing`, show a spectate camera and a "next round in N" label; they enter `participants` only on the next snapshot.

Teams: either the `Teams` service (`Team.AutoAssignable`, `Team.TeamColor`, `Player.Team`, `Team:GetPlayers()` with `PlayerAdded`/`PlayerRemoved` events, all confirmed in the Teams docs) or your own `{[Player]: "Red"|"Blue"}` table. Own table is simpler when teams exist only for a round and you want exact balancing: shuffle the participant list, then deal alternately.

Teleport to a match place (server script only; client `Teleport()` is deprecated):
```luau
--!strict
local TeleportService = game:GetService("TeleportService")
local HttpService = game:GetService("HttpService")

local ATTEMPT_LIMIT, RETRY_DELAY, FLOOD_DELAY = 5, 1, 15   -- example values from the docs, not requirements

-- kit config: ATTEMPT_LIMIT / RETRY_DELAY / FLOOD_DELAY at the top; placeId and matchData are arguments, never hardcoded
local function sendToMatch(placeId: number, players: {Player}, matchData: {[string]: any}): boolean
	local options = Instance.new("TeleportOptions")
	options.ReservedServerId = HttpService:GenerateGUID(false)   -- first teleport with a new id creates the server
	options:SetTeleportData(matchData)                           -- NOT secure: client can read it
	local attempts, ok = 0, false
	repeat
		attempts += 1
		ok = pcall(function()
			TeleportService:TeleportAsync(placeId, players, options)
		end)
		if not ok then task.wait(RETRY_DELAY) end
	until ok or attempts >= ATTEMPT_LIMIT
	return ok
end

TeleportService.TeleportInitFailed:Connect(function(player, result, message)
	if result == Enum.TeleportResult.Flooded then task.wait(FLOOD_DELAY) end
	-- Flooded: wait longer; Failure: retry; anything else is an invalid teleport. Put the player back in the lobby UI.
end)
```
Receiving server: `player:GetJoinData().TeleportData` (server) or `TeleportService:GetLocalPlayerTeleportData()` (client). Validate it; put anything that decides rewards or loadouts in a DataStore or MemoryStore keyed by the reserved server id, not in TeleportData.

Matchmaking queue (MemoryStore, in the lobby place): add on "Play", a single matchmaker loop reads, groups, teleports, removes.
```luau
--!strict
local MemoryStoreService = game:GetService("MemoryStoreService")
local queue = MemoryStoreService:GetQueue(QUEUE_NAME, 60)   -- QUEUE_NAME in the config table   -- 60 s invisibility timeout (default is 30)

local function enqueue(userId: number)
	pcall(function() queue:AddAsync(userId, 30, 0) end)   -- expires in 30 s; priority 0 = FIFO
end

local function drain(need: number): {number}
	local ok, items, id = pcall(function() return queue:ReadAsync(need, true, 5) end)   -- allOrNothing = true
	if not ok or not items or #items < need then return {} end
	pcall(function() queue:RemoveAsync(id) end)   -- remove right after processing so nobody is matched twice
	return items
end
```
Items not removed become visible again after the invisibility timeout (docs), so a crashed matchmaker does not lose players.

## Gotchas
- `TeleportData` is visible to the client and unencrypted. The docs say not to pass secure data through it.
- A `TeleportAsync` call can succeed and still fail at the last moment with no error; only `TeleportInitFailed` tells you. Handle both.
- Teleporting discards local data for that user, so persist anything needed on the destination before you send them.
- Team Test limits: only `TeleportAsync` works, same GameId, VIP teleports fail, and `PrivateServerId`/`JobId` are empty in plain Test. Test real teleports in a published place.
- Players who leave during `Intermission` can drop you below `MIN_PLAYERS` after the wait; re-check, as the snippet does.
- Never `task.wait(ROUND_LENGTH)` and then trust the result. Poll the win condition so the round can end early; one loop, one place that decides.
- Memory store queue numeric limits (item size, request budget) were not on the pages read. Check the Memory Stores limits page before sizing a queue.
- ReadAsync parameter meanings beyond the docs example (`allOrNothing`, `waitTimeout`) are as I read them in the example (`ReadAsync(1, false, 30)`); confirm in the class reference.

## Related
- [[rbx-combat-and-hitboxes]] — win conditions are usually kills; keep damage authority in one place
- [[rbx-reusable-game-kit]] — where RoundManager sits in the base template
- [[rbx-quests-and-progression]] — pay round rewards and progress through one reporter
- [[networking-and-security]] — the lobby "Play"/"Ready" remotes need the same validation and rate limits
- [[data-and-saving]] — save before teleporting; profile is released when the player leaves
- [[small-multiplayer-netcode]] — authority and tick-rate background
- [[genre-social-deduction-party]] — why deduction rounds are fun

## Sources (checked 2026-12-03)
- https://create.roblox.com/docs/projects/teleporting
- https://create.roblox.com/docs/cloud-services/memory-stores/queue
- https://create.roblox.com/docs/reference/engine/classes/MemoryStoreService
- https://create.roblox.com/docs/reference/engine/classes/Teams
- https://create.roblox.com/docs/reference/engine/classes/Players
