---
description: 'Luau typing, task library, tagging, cleanup (Trove/Promise), table perf and Parallel Luau rules; read before writing or reviewing any Luau.'
tags: [roblox]
updated: 2026-12-03
---
# Luau patterns

## Recommendations
- Start every script and module with `--!strict`. `--!nonstrict` treats unannotated parameters as `any`, so mismatches pass silently.
- One ModuleScript per system, returns a table, `export type` for shared shapes, annotate every public function signature.
- Use the `task` library for all waiting and scheduling; `task.wait()` with no argument resumes next Heartbeat.
- Drive world objects through CollectionService tags, not hardcoded paths. Connect the signals first, then loop `GetTagged`.
- Anything that connects signals or binds per-object state gets a Trove (or manual Disconnect) so it cleans up with the owner.
- Always end a Promise chain with `:catch`. Prefer plain `pcall` + early return unless chaining/cancellation is truly needed.
- Hot paths: table constructor literals, `table.create(n)` for known-size arrays, `obj:Method()` calls, no closures created per frame.

## How-to / examples
Type syntax cheatsheet:
```luau
--!strict
export type Item = {Id: string, Price: number, Tags: {string}?}   -- ? = optional
type Handler<T> = (player: Player, payload: T) -> ()
local scores: {[Player]: number} = {}
local function add(x: number, ...: number): number end            -- variadic annotated in definition
type Sum = (...number) -> number                                   -- in a function TYPE it is ...number
local n = someAny :: number                                        -- cast; `:: any` always allowed
```
task library:
```luau
task.spawn(fn, ...)        -- runs immediately
task.defer(fn, ...)        -- runs after current code finishes
local t = task.delay(5, fn); task.cancel(t)
local dt = task.wait(1)    -- returns elapsed
```
Tag pattern (signals first, then existing):
```luau
CollectionService:GetInstanceAddedSignal(TAG):Connect(attach)
CollectionService:GetInstanceRemovedSignal(TAG):Connect(detach)
for _, inst in CollectionService:GetTagged(TAG) do attach(inst) end
```
Player lifecycle (handle players present before the script ran):
```luau
for _, p in Players:GetPlayers() do task.spawn(onJoin, p) end
Players.PlayerAdded:Connect(onJoin)
Players.PlayerRemoving:Connect(onLeave)
```
Trove (`sleitnick/trove@1.8.0` on Wally):
```luau
local trove = Trove.new()
trove:Connect(part.Touched, onTouch)
trove:Add(tween)                -- Destroy/cleanup method picked automatically
trove:BindToRenderStep("Cam", 200, update)
trove:Clean()                   -- or :Destroy(); order of cleanup NOT guaranteed
```
Promise (evaera): cancellation only stops handlers; cancel real work in `onCancel`:
```luau
Promise.new(function(resolve, reject, onCancel)
	local c = signal:Connect(resolve)
	onCancel(function() c:Disconnect() end)
end)
```
Table perf (luau.org/performance): build objects in one literal (`{x=0,y=0,z=0}`), `table.create(n)` then fill with explicit indices, `table.insert` when size unknown, keep field names constant, `__index` pointing directly at a table (not a function or deep chain).

## Gotchas
- `(...: number) -> number` is a syntax error in a function type; write `(...number) -> number`.
- There is no `table` type; use `{T}` or `{[K]: V}`.
- Literal types reject other values: `local t: true = false` errors.
- `Trove:Extend()` does not move existing objects into the sub-trove. `Trove:AttachToInstance` errors if the instance is not in the game tree.
- Cancelled Promises never resolve or reject, so `andThen`/`catch` do not fire; use `finally` for cleanup. A missing `catch` produces an unhandled-rejection warning.
- Parallel Luau: `require()` is not allowed in a parallel phase; require first. Instances cannot be modified in parallel; `task.synchronize()` first and re-check state (e.g. `hitPart.Parent`) afterward. Only code under an `Actor` can desynchronize; `task.desynchronize` elsewhere errors. `ConnectParallel` already runs in parallel, no desynchronize needed.
- Closures passed to `table.sort`/`pcall` in hot paths still allocate; the compiler only caches closures with no upvalues or immutable module-scope upvalues.
- Do not use `Trove` or `Promise` in a hot loop to "be tidy"; they allocate.

## Related
- [[roblox-resources]] — RbxUtil and Creator Docs pages used
- [[ui-and-feel]] — TweenService and input code for ScreenGuis
- [[eng-concurrency-mental-models]] — what task.spawn and Parallel Luau really do
- [[math-vectors-and-transforms]] — vector math behind CFrame work

## Sources
- https://create.roblox.com/docs/luau/type-checking
- https://luau.org/types (intro page only)
- https://luau.org/performance
- https://create.roblox.com/docs/reference/engine/libraries/task
- https://create.roblox.com/docs/reference/engine/classes/CollectionService
- https://create.roblox.com/docs/scripting/luau/parallel-luau
- https://sleitnick.github.io/RbxUtil/api/Trove
- https://eryn.io/roblox-lua-promise/docs/WhyUsePromises
- https://madstudioroblox.github.io/ProfileStore/tutorial/ (player lifecycle pattern)

Related: [[networking-and-security]], [[data-and-saving]], [[performance]]
