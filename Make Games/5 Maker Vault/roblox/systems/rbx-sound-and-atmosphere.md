---
description: 'Positional sound placement and roll-off, sound groups, the newer Audio API objects, Lighting/Atmosphere/post-effect properties and a reusable per-game mood preset kit for horror and other moods. Read before adding audio or tuning a scene look.'
tags: [roblox, systems]
updated: 2026-12-03
---
# Sound and atmosphere

## Recommendations
- Kit module `MoodKit` (client): a table of named presets (`{lighting = {...}, atmosphere = {...}, effects = {...}, music = ...}`) and one call `MoodKit.apply(name, tweenTime)`. Games ship their own preset table; the kit is the same everywhere.
- Mood changes happen on the client (per-player), tweened, so a jump scare or sanity effect never affects other players. Docs: effects added to `Lighting` apply to everyone, effects added to the `Camera` apply only to that player.
- 3D sounds go on the thing that makes them (a Part or Attachment); music and ambience live in `SoundService` so they do not depend on position.
- Reuse Sound instances and `SoundGroup`s; do not create and destroy a Sound per footstep. Randomise `PlaybackSpeed` a little for variation.
- Keep `Volume` modest: it ranges 0-10 and multiplies, values above about 2 are rarely needed (docs).

## How-to / examples
Sound placement (Sound objects guide):
- Child of a block/sphere/cylinder Part: volumetric, emits from the whole surface (enable `SoundService.VolumetricAudio`).
- Child of an Attachment, MeshPart, TrussPart or wedge: point source from one position (explosions, impacts, dialogue, a monster's growl).
- Inside `SoundService` or `Workspace`: same volume and pan everywhere (music, UI, ambience beds).
- Roll-off: `RollOffMode` is `Inverse` (default), `Linear`, `InverseTapered`, or `LinearSquare`; `RollOffMinDistance` and `RollOffMaxDistance` in studs. Linear with a low min and a higher max gives a smooth predictable fade (DevForum opinion, not official). The SoundService roll-off scale only applies to Inverse/InverseTapered and not to 2D sounds.
- Group several Sounds under a `SoundGroup` to change volume together: separate groups for Music, SFX, Voice and wire the settings sliders to `soundGroup.Volume`.

Audio objects (newer API, class-level facts only): `AudioPlayer` plays an asset, `AudioEmitter` is a virtual speaker in the 3D world (`PositionType` defaults to `Parent`; `PositionInstance` can redirect), `AudioListener` is a virtual microphone, and a `Wire` connects outputs to inputs; emitters and listeners hear each other when they share an interaction group; effects such as `AudioReverb` and `AudioEcho` sit between wires; `AudioDeviceOutput` is the final device. I read search summaries of the class pages only, not the guides. Use legacy `Sound` for simple positional sounds, and the Audio API when you need effect chains or per-player listeners.

One-shot helper (client kit):
```luau
--!strict
local Debris = game:GetService("Debris")
local SoundService = game:GetService("SoundService")

local SfxKit = {}
local rng = Random.new()
export type Cue = { id: string, volume: number?, speedJitter: number?, group: SoundGroup? }

function SfxKit.playAt(cue: Cue, parent: Instance)   -- parent: Part or Attachment makes it positional
	local s = Instance.new("Sound")
	s.SoundId = cue.id
	s.Volume = cue.volume or 1
	s.PlaybackSpeed = 1 + (rng:NextNumber() - 0.5) * 2 * (cue.speedJitter or 0.06)
	s.RollOffMode = Enum.RollOffMode.Linear
	s.RollOffMinDistance, s.RollOffMaxDistance = 6, 80
	if cue.group then s.SoundGroup = cue.group end
	s.Parent = parent
	s:Play()
	Debris:AddItem(s, 5)   -- fine for rare one-shots; pool for footsteps (see Gotchas)
end
return SfxKit
```
Mood preset kit:
```luau
--!strict
local Lighting = game:GetService("Lighting")
local TweenService = game:GetService("TweenService")

export type Preset = {
	lighting: {[string]: any},      -- e.g. Ambient, OutdoorAmbient, Brightness, ClockTime, ExposureCompensation
	atmosphere: {[string]: any}?,   -- Density, Offset, Color, Decay, Glare, Haze
	colorCorrection: {[string]: any}?, -- Brightness, Contrast, Saturation, TintColor
}
local MoodKit = {}
local presets: {[string]: Preset} = {}
function MoodKit.register(p: {[string]: Preset}) presets = p end

local function tweenProps(inst: Instance, props: {[string]: any}, t: number)
	TweenService:Create(inst, TweenInfo.new(t, Enum.EasingStyle.Sine), props):Play()
end
function MoodKit.apply(name: string, t: number?)
	local p = presets[name]
	if not p then return end
	local dur = t or 1.5
	tweenProps(Lighting, p.lighting, dur)
	local atm = Lighting:FindFirstChildOfClass("Atmosphere")
	if atm and p.atmosphere then tweenProps(atm, p.atmosphere, dur) end
	local cc = Lighting:FindFirstChildOfClass("ColorCorrectionEffect")
	if cc and p.colorCorrection then tweenProps(cc, p.colorCorrection, dur) end
end
return MoodKit
```
Properties that exist (docs): Lighting: `Ambient`, `OutdoorAmbient`, `Brightness`, `ExposureCompensation`, `ColorShift_Top/Bottom`, `GlobalShadows`, `ShadowSoftness` (Realistic style only), `LightingStyle`, `ClockTime`/`TimeOfDay`, `EnvironmentDiffuseScale`, `EnvironmentSpecularScale`, `PrioritizeLightingQuality`. Atmosphere: `Density` (particles in air, blocks view), `Offset` (horizon silhouette vs blending into sky), `Haze`, `Color`, `Glare` (needs Haze > 0), `Decay` (needs Glare and Haze > 0). Post effects: `BloomEffect`, `BlurEffect`, `ColorCorrectionEffect` (`Brightness`, `Contrast`, `Saturation`, `TintColor`), `DepthOfFieldEffect`, `SunRaysEffect`, `ColorGradingEffect` (`TonemapperPreset`: Default or Retro).

Horror starting preset [rule, my values, tune by eye in Studio]:
```luau
local horror: Preset = {
	lighting = { Brightness = 0.4, Ambient = Color3.fromRGB(18, 20, 26), OutdoorAmbient = Color3.fromRGB(22, 24, 30), ExposureCompensation = -0.4, ClockTime = 0 },
	atmosphere = { Density = 0.45, Offset = 0.0, Haze = 2.2, Color = Color3.fromRGB(30, 34, 42) },
	colorCorrection = { Saturation = -0.25, Contrast = 0.12, TintColor = Color3.fromRGB(215, 225, 240) },
}
```
Audio side of horror: sparse ambience bed, low-pass or reverb on indoor spaces, proximity-driven monster layers (distance from [[rbx-npc-ai-and-pathfinding]] state), long silences before a stinger, heartbeat volume tied to the stamina or fear value ([[rbx-character-and-camera]]).

## Gotchas
- Docs warn that depending on Studio settings some effects may not show; set Editor Quality Level to highest in Studio rendering settings to judge them.
- Atmosphere `Glare` and `Decay` do nothing unless `Haze` is above 0 (and Decay needs Glare too).
- Roblox audio must be uploaded under the experience's permissions; unapproved or restricted assets are silent at runtime. Mood-critical sounds should be uploaded to the group or account that owns the game.
- `Lighting.Technology` choices and post-effect GPU cost were not on the pages I read; check on a low-end mobile device before shipping heavy fog plus bloom plus DoF ([[performance]]).
- Destroying a `Sound` that is still playing cuts it; use `Debris:AddItem` after it ends, or pool.
- Sounds with `RollOffMaxDistance` very large cost mixing for little gain; keep to the audible range.
- Do not tween properties of the `Lighting` service from the server in a per-player moment, it changes it for everyone.

## Related
- [[rbx-npc-ai-and-pathfinding]] — NPC state drives proximity layers
- [[rbx-character-and-camera]] — heartbeat, breathing and camera effects share a fear value
- [[performance]] — measure render cost on weak devices
- [[ui-and-feel]] — UI sound and feedback timing
- [[game-feel]] — audio variation and juice recipes
- [[gl-audio-by-engine]] — buses, ducking and 3D sound across engines
- [[gl-audio-design]] — engine-independent buses, ducking and adaptive music

## Sources (checked 2026-12-03)
- https://create.roblox.com/docs/sound/objects
- https://create.roblox.com/docs/reference/engine/enums/RollOffMode (via search summary)
- https://create.roblox.com/docs/environment/lighting
- https://create.roblox.com/docs/environment/atmosphere
- https://create.roblox.com/docs/environment/post-processing-effects
- https://create.roblox.com/docs/reference/engine/classes/AudioEmitter (search summary only)
