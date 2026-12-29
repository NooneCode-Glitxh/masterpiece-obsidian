---
description: 'Sprint/stamina with server authority and instant client feel, ContextActionService input binding, head bob and camera shake on RenderStep, first-person horror camera, Animator usage; MovementKit shape. Read before touching character speed, camera or input.'
tags: [roblox, systems]
updated: 2026-12-03
---
# Character and camera

## Recommendations
- Kit modules: `StaminaKit` (server state, config at the top) and `CameraKit` (client: shake, bob, FOV punch). Inputs and numbers are config, never hardcoded to a game.
- The client owns its own character simulation, so the client applies the speed change at once on key press (instant feel, priority 1). The server independently sets the same value from the same intent and owns stamina, so the HUD and anti-cheat read the server's truth.
- Bind input with `ContextActionService:BindAction` so touch buttons and gamepad come free and tools can unbind on unequip.
- Camera work happens at `RunService:BindToRenderStep` with a priority after the default camera; clean up with `UnbindFromRenderStep`.
- Per-frame code allocates nothing: reuse CFrames/Vector3 locals, no closures created per frame ([[luau-patterns]]).

## How-to / examples
Sprint + stamina. Client sends intent only; both sides set `WalkSpeed`:
```luau
--!strict
-- Shared config module (ReplicatedStorage), the only thing a game edits:
local Config = { walk = 12, sprint = 20, maxStamina = 100, drainPerSec = 20, regenPerSec = 12, regenDelay = 1.0, minToStart = 15 }
return Config
```
Server (kit):
```luau
--!strict
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local Config = require(game:GetService("ReplicatedStorage").StaminaConfig)

local sprinting: {[Player]: boolean} = {}
local stamina: {[Player]: number} = {}
local lastDrain: {[Player]: number} = {}

local function setSpeed(p: Player, fast: boolean)
	local hum = p.Character and p.Character:FindFirstChildOfClass("Humanoid")
	if hum then hum.WalkSpeed = if fast then Config.sprint else Config.walk end
end

sprintRemote.OnServerEvent:Connect(function(p: Player, want: unknown)
	if typeof(want) ~= "boolean" then return end
	local s = stamina[p] or Config.maxStamina
	if want and s < Config.minToStart then want = false end       -- server decides
	sprinting[p] = want
	setSpeed(p, want)
end)

RunService.Heartbeat:Connect(function(dt: number)
	for _, p in Players:GetPlayers() do
		local s = stamina[p] or Config.maxStamina
		if sprinting[p] then
			s = math.max(0, s - Config.drainPerSec * dt)
			lastDrain[p] = os.clock()
			if s == 0 then sprinting[p] = false; setSpeed(p, false) end
		elseif os.clock() - (lastDrain[p] or 0) > Config.regenDelay then
			s = math.min(Config.maxStamina, s + Config.regenPerSec * dt)
		end
		stamina[p] = s
		p:SetAttribute("Stamina", s)      -- attribute replicates for the HUD; fine at this rate [rule]
	end
end)
Players.PlayerRemoving:Connect(function(p) sprinting[p], stamina[p], lastDrain[p] = nil, nil, nil end)
```
Client (instant press feedback, then confirm by server):
```luau
--!strict
local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")

local function onSprint(_: string, state: Enum.UserInputState): Enum.ContextActionResult
	local hum = Players.LocalPlayer.Character and Players.LocalPlayer.Character:FindFirstChildOfClass("Humanoid")
	local on = state == Enum.UserInputState.Begin
	if hum then hum.WalkSpeed = if on then Config.sprint else Config.walk end   -- local prediction
	sprintRemote:FireServer(on)
	return Enum.ContextActionResult.Sink
end
ContextActionService:BindAction("Sprint", onSprint, true, Enum.KeyCode.LeftShift, Enum.KeyCode.ButtonL3)
ContextActionService:SetTitle("Sprint", "Run")      -- touch button label
```
`BindAction(name, handler, createTouchButton, ...inputTypes)`; handler gets `(name, InputState, InputObject)`; return `Sink` to consume or `Pass` to let lower-priority binds see it; `nil` counts as Sink; `UnbindAction` when the context ends. The client also forces back to walk when the server's `Stamina` attribute hits 0.
Anti-cheat sanity (tuning is [rule], verify in Server & Clients mode): on the server, sample `root.AssemblyLinearVelocity` horizontal magnitude every 0.5 s and flag or reset if it stays above `Config.sprint * 1.3`.

Head bob (pattern from the Humanoid docs sample: lerp `Humanoid.CameraOffset` using `MoveDirection`):
```luau
--!strict
local RunService = game:GetService("RunService")
local bobT, speedLerp = 0, 0
RunService.RenderStepped:Connect(function(dt: number)   -- docs say BindToRenderStep is preferred; use it in production
	local hum = char:FindFirstChildOfClass("Humanoid") :: Humanoid
	local moving = hum.MoveDirection.Magnitude > 0.1
	speedLerp += ((if moving then 1 else 0) - speedLerp) * math.min(1, dt * 8)
	bobT += dt * 9 * speedLerp
	hum.CameraOffset = Vector3.new(math.cos(bobT * 0.5) * 0.12, math.abs(math.sin(bobT)) * 0.12, 0) * speedLerp
end)
```
Camera shake: RbxUtil `Shake` (Wally, `sleitnick/shake`). Docs: `Shake.new()`, then `Amplitude`, `Frequency`, `FadeInTime`, `FadeOutTime`, `SustainTime`, `PositionInfluence`, `RotationInfluence`, then `Start()` and `BindToRenderStep(name, priority, callback)` with `Shake.NextRenderName()`; callback gets `(position, rotation, isDone)`.
```luau
--!strict
local function shakeCamera(amp: number, freq: number, fadeOut: number)
	local s = Shake.new()
	s.FadeInTime, s.FadeOutTime = 0, fadeOut
	s.Amplitude, s.Frequency = amp, freq
	s.RotationInfluence = Vector3.new(0.1, 0.1, 0.1)
	s:Start()
	s:BindToRenderStep(Shake.NextRenderName(), Enum.RenderPriority.Last.Value, function(pos, rot, _done)
		workspace.CurrentCamera.CFrame *= CFrame.new(pos) * CFrame.Angles(rot.X, rot.Y, rot.Z)
	end)
end
```
Wrap it as `CameraKit.shake(preset)` with presets in config (`hit = {amp=0.4, freq=40, fadeOut=0.25}`) so every game reuses the call and tunes the table. Starting values are placeholders; tune by playing ([[game-feel]]).

First-person horror camera: `Player.CameraMode = Enum.CameraMode.LockFirstPerson` (names from memory of the API; confirm in the reference). Hide the head/hat for the local view via `BasePart.LocalTransparencyModifier` on the character parts if you show arms; limit look angles with a scriptable camera only if default feels wrong. Scriptable route: set `Camera.CameraType = Enum.CameraType.Scriptable` and write `Camera.CFrame` every frame at `RenderPriority.Camera + 1` (I did not verify the exact enum member names on the Camera page; see Gotchas).

Animations: load on the `Animator` (`Animator:LoadAnimation(animation)` returns an `AnimationTrack`; `GetPlayingAnimationTracks()`, `GetTrackByAnimationId(id)` and an `AnimationPlayed` event exist). Preload tracks once per character, keep them in a table, call `:Play()`/`:Stop()`; do not call `LoadAnimation` per swing. Hit-frame events: `track:GetMarkerReachedSignal("Hit")` for combat timing (a signal on AnimationTrack, not covered by the pages I fetched).

## Gotchas
- Client sets `WalkSpeed` locally for feel; if the server value differs, the server value wins on replication and the player rubber-bands. Always apply identical numbers from the shared config.
- `Humanoid.MoveDirection` and `Health` are marked Not Replicated in the reference, so read `MoveDirection` only on the machine that simulates the character.
- `RenderStepped:Connect` works but docs say prefer `BindToRenderStep`; unbind when the context ends (death, menu) or shakes stack.
- Setting `Camera.CFrame` in `Scriptable` mode every frame disables the default camera and zoom; keep an escape (menus, cutscenes) that restores `CameraType.Custom`.
- Touch: `createTouchButton = true` auto-creates the button; `GetButton` yields and returns nothing on non-touch, so nil-check.
- Do not use attributes for 60 Hz data; stamina updates at Heartbeat rate here are acceptable for one number per player, not for many ([[performance]]).

## Related
- [[rbx-combat-and-hitboxes]] — sprint and swing interplay, hit-frame markers
- [[rbx-sound-and-atmosphere]] — footstep, breathing and heartbeat audio keyed to stamina
- [[ui-and-feel]] — input adaptation and mobile thumb zones for the sprint button
- [[game-feel]] — shake and hit-stop recipes
- [[rbx-reusable-game-kit]] — shared config module pattern
- [[gl-player-by-engine]] — player controller patterns across engines
- [[gl-input-by-engine]] — action mapping and buffering across engines
- [[gl-visual-by-engine]] — camera shake and hit feedback across engines

## Sources (checked 2026-12-03)
- https://create.roblox.com/docs/reference/engine/classes/ContextActionService
- https://create.roblox.com/docs/reference/engine/classes/Humanoid
- https://create.roblox.com/docs/reference/engine/classes/Camera
- https://create.roblox.com/docs/reference/engine/classes/RunService
- https://create.roblox.com/docs/reference/engine/classes/Animator
- https://sleitnick.github.io/RbxUtil/api/Shake
