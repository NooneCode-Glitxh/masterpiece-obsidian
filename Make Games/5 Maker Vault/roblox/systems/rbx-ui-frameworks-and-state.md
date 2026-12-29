---
description: 'When to use vanilla Luau UI vs React Luau vs Fusion, plus a client state-store pattern and server-to-client state sync (attributes, snapshot plus delta over remotes); read before building a HUD, shop or inventory screen or picking a UI library.'
tags: [roblox, systems]
updated: 2026-12-03
---
# UI frameworks and state

## Recommendations
- Default to vanilla for a small HUD (a few labels and bars): module per screen, a `show/hide/update` API, Trove for connections ([[luau-patterns]]). Fewest moving parts.
- Reach for React Luau when a screen has lists that change (inventory, shop, leaderboard) and many states. Fusion is the alternative if you prefer scopes and reactive values to components.
- Whatever the library, put game state in one client store and make UI a pure function of it. Sync from the server into the store, never from UI into the server's truth.
- Kit shape: `UiShell` (ScreenGui layers, router, toast and modal slots) shared between games; each game supplies screens. See [[rbx-reusable-game-kit]].

## How-to / examples
Options, facts as read:
- **React Luau** (`Roblox/react-luau`, GitHub marks it a read-only mirror): a Luau translation of ReactJS 17.x, "comprehensive, but not exhaustive". Adds Bindings, signals-style state that does not re-render, meant for animation. Wally package `roblox/react` linked from its README; the docs site is react-luau.dev. Version number and the Wally names for ReactRoblox were not stated on the page I read, check the registry.
```luau
--!strict
local React = require(Packages.React)
local ReactRoblox = require(Packages.ReactRoblox)
local Players = game:GetService("Players")
local e = React.createElement

local function Coins(props: { amount: number })
	return e("TextLabel", {
		Size = UDim2.fromOffset(160, 36), BackgroundTransparency = 1,
		Text = `Coins: {props.amount}`, TextXAlignment = Enum.TextXAlignment.Left,
	})
end

local root = ReactRoblox.createRoot(Instance.new("Folder"))
root:render(ReactRoblox.createPortal(e("ScreenGui", { ResetOnSpawn = false }, { Coins = e(Coins, { amount = 0 }) }),
	Players.LocalPlayer:WaitForChild("PlayerGui")))
```
- **Fusion** (dphfox/Fusion, docs elttob.uk/Fusion): `scope:Value`, `scope:Computed(function(use) ... end)`, `scope:Observer`, `scope:New "Class" {...}`, `Children`, `OnEvent`, `Spring`, `Tween`. Version shown in my fetch is the 0.3 doc line; APIs changed between Fusion versions, so pin the version in `wally.toml` and read that version's docs.
```luau
local scope = Fusion:scoped()
local count = scope:Value(0)
local button = scope:New "TextButton" {
	Text = scope:Computed(function(use) return "Clicked " .. use(count) end),
	[OnEvent "Activated"] = function() count:set(peek(count) + 1) end,
}
```
(The doc page had no counter example; this is a sketch from the documented pieces.)
- **Roact** is the older library React Luau replaces; do not start new work on it [rule].
- **Vanilla** needs no dependency and no build step, and starts faster; its cost is manual updates.

Client store, framework-agnostic (about 30 lines, every game reuses it):
```luau
--!strict
export type Store<T> = { get: () -> T, set: (patch: {[string]: any}) -> (), subscribe: ((T) -> ()) -> () -> () }

local function createStore<T>(initial: T): Store<T>
	local state = initial :: any
	local subs: {(T) -> ()} = {}
	return {
		get = function() return state end,
		set = function(patch)
			local nextState = table.clone(state)
			for k, v in patch do nextState[k] = v end
			state = nextState                      -- new table each change: subscribers compare by identity
			for _, f in subs do f(state) end
		end,
		subscribe = function(f)
			table.insert(subs, f)
			return function() local i = table.find(subs, f); if i then table.remove(subs, i) end end
		end,
	}
end
return createStore
```
React: a `useStore` hook calling `subscribe` in `useEffect`; Fusion: a `Value` fed by `subscribe`; vanilla: one `render(state)` function.

Server to client sync, in order of simplicity:
1. **Attributes** on the Player or a folder: `player:SetAttribute("Coins", n)`; client `GetAttributeChangedSignal("Coins")`. Perfect for a handful of scalars. Not for big tables or 60 Hz data.
2. **Snapshot + deltas over remotes.** On join the client asks once (`RemoteFunction:InvokeServer("state")`, client to server only) and receives a full snapshot; afterwards the server fires `RemoteEvent` deltas `{seq, patch}`. The client ignores any delta with `seq` not equal to `last+1` and re-requests the snapshot. Use `UnreliableRemoteEvent` only for disposable data with sequence numbers ([[networking-and-security]]).
3. **Value instances / replicated folders** for lists that clients should just mirror (equipped pets of every player).
Keep the server as the only writer; UI buttons fire intent remotes ("buy item id"), and the UI changes only when the delta returns, with an optimistic flash if latency matters.

Scaling and layout rules live in [[ui-and-feel]] (UDim2 scale, size constraints, thumb zones).

## Gotchas
- Re-rendering on every `Heartbeat` tick of server data is how UI becomes the frame-time problem. Update on change only, throttle bars to 10-20 Hz.
- React Luau elements for ScreenGuis need `ResetOnSpawn = false` or they are rebuilt each respawn.
- Fusion version drift: examples online use older `Value(0)` syntax without scopes; mixing versions fails in confusing ways.
- Bindings (React Luau) are for animation values; putting game state in them skips re-rendering and desyncs the tree.
- Parent a `ScreenGui` created in code to `PlayerGui`; a gui in `ReplicatedStorage` never shows.
- Do not read `Player.Character` state in UI without handling respawn: re-subscribe on `CharacterAdded`.

## Related
- [[ui-and-feel]] — scaling, constraints, tween snippets, input adaptation
- [[game-menus-and-hud]] — what players expect in menus and HUDs
- [[rbx-reusable-game-kit]] — UI shell layering shared across games
- [[networking-and-security]] — remote delivery rules the sync pattern relies on
- [[luau-patterns]] — Trove for vanilla UI cleanup
- [[eng-state-and-data-modeling]] — one source of truth and derived state

## Sources (checked 2026-12-03)
- https://github.com/Roblox/react-lua (README)
- https://elttob.uk/Fusion/0.3/
- https://create.roblox.com/docs/scripting/events/remote (via [[networking-and-security]])
