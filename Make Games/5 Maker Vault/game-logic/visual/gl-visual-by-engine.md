---
description: 'How to build camera shake, hit feedback, particles and post-processing in Roblox Luau, Godot 4 and Unity 6 (Cinemachine, URP Volumes, VFX Graph), with sketches, gotchas and the shared Roblox effects kit. Read when adding juice or setting the look.'
tags: [game-logic, visual, by-engine, roblox, godot, unity, vfx, post-processing]
updated: 2026-12-03
---
# Visual system: by engine

Rules first: [[gl-visual-design]].

### Roblox
**Shared kit:** `Feedback.play(kind, pos)` mapped to a profile table, a camera shaker, a damage-number pool, Lighting presets (Atmosphere, ColorCorrection, Bloom). **Per game:** profile contents, palette, particle art. **Quality floor:** cap live ParticleEmitters, no per-hit Instance churn (pool or `Debris`), mobile tested, shake optional.

APIs from memory, unverified against docs this session: `RunService.RenderStepped` / `BindToRenderStep` with `Enum.RenderPriority.Camera.Value + 1` to add shake after the camera; `ParticleEmitter:Emit(n)`; `Highlight`; `Lighting` effects `BloomEffect`, `ColorCorrectionEffect`, `DepthOfFieldEffect`, `Atmosphere`; `TweenService`; `Debris:AddItem`. Verified: `workspace.CurrentCamera` and Humanoid health events (see [[gl-player-by-engine]]).
```lua
--!strict
local RS = game:GetService("RunService")
local cam = workspace.CurrentCamera
local trauma = 0
local function shake(amount: number) trauma = math.min(trauma + amount, 1) end
RS:BindToRenderStep("Shake", Enum.RenderPriority.Camera.Value + 1, function(dt)
	trauma = math.max(trauma - dt * 2, 0)
	local s = trauma * trauma * 0.4
	cam.CFrame *= CFrame.Angles(math.noise(os.clock() * 25, 1) * s, math.noise(os.clock() * 25, 2) * s, 0)
end)
```
Gotchas: shake the camera CFrame after the default camera script runs, not before; client-side effects keep the server cheap, so replicate only the event; each ParticleEmitter has a cost even idle, so toggle `Enabled`. Depth: [[rbx-sound-and-atmosphere]], [[ui-and-feel]], [[performance]], [[rbx-character-and-camera]], kit [[rbx-reusable-game-kit]].

### Godot 4
`Camera3D` with a shake offset on a parent pivot, `GPUParticles3D` / `CPUParticles3D` (CPU variant is the safer choice for web exports), `AnimationPlayer`, `Tween` (`create_tween()`), `WorldEnvironment` with `Environment` (glow, tonemap, adjustments, fog, SSAO), `ShaderMaterial` for flash and dissolve, `VisualInstance3D` visibility ranges for LOD, `Engine.time_scale` for global slow-mo.
```gdscript
extends Camera3D
var trauma := 0.0
func add_trauma(a: float) -> void: trauma = minf(trauma + a, 1.0)
func _process(delta: float) -> void:
	trauma = maxf(trauma - delta * 2.0, 0.0)
	var s := trauma * trauma
	h_offset = randf_range(-1, 1) * s * 0.3
	v_offset = randf_range(-1, 1) * s * 0.3
func hitstop(frames: int) -> void:
	Engine.time_scale = 0.05
	await get_tree().create_timer(frames / 60.0, true, false, true).timeout  # ignore time scale
	Engine.time_scale = 1.0
```
Gotchas: a timer must ignore time scale or hit-stop never ends (the fourth argument `ignore_time_scale`, from memory); prefer shaking `h_offset`/`v_offset` so aiming rays are unaffected; GPU particle shaders compile on first use and can hitch, so warm them at load. Depth: [[godot-shaders-and-vfx]], [[moody-3d-look-godot]], [[godot-3d-performance]], [[godot-ui-and-themes]].

### Unity 6
Cinemachine 3: `CinemachineCamera`, `CinemachineBrain`, and impulse components (`CinemachineImpulseSource`, `CinemachineImpulseListener`) for shake; names from memory, but the docs confirm Cinemachine is a core package from Unity 6.6. URP `Volume` with overrides (Bloom, Color Adjustments, Vignette, Film Grain) switched per zone; `ParticleSystem` for simple effects, VFX Graph for GPU-heavy ones; `Time.timeScale` and `WaitForSecondsRealtime` for hit-stop; `LODGroup` for LOD; `Renderer.SetPropertyBlock` for per-instance hit flash without new materials.
```csharp
public class HitFlash : MonoBehaviour {
    static readonly int Flash = Shader.PropertyToID("_Flash");
    Renderer r; MaterialPropertyBlock mpb;
    void Awake() { r = GetComponent<Renderer>(); mpb = new MaterialPropertyBlock(); }
    public IEnumerator Run(float t = 0.08f) {
        r.GetPropertyBlock(mpb); mpb.SetFloat(Flash, 1); r.SetPropertyBlock(mpb);
        yield return new WaitForSecondsRealtime(t);
        mpb.SetFloat(Flash, 0); r.SetPropertyBlock(mpb);
    }
}
```
Gotchas: `Time.timeScale = 0` stops `Update` animations and `WaitForSeconds`, use the realtime variants; mobile URP wants a small post stack; instantiate effects from pools. Depth: [[unity-urp-look-and-psx]], [[unity-performance]], [[unity-architecture-patterns]].

## Related
- [[gl-visual-design]] — which cues and why
- [[gl-audio-by-engine]] — pair every effect with a sound event
- [[gl-player-by-engine]] — damage events that trigger feedback
- [[gl-world-by-engine]] — lighting presets per zone
- [[gl-system-and-core-by-engine]] — quality settings plumbing
- [[game-feel]] — Godot juice recipes in depth
- [[godot-shaders-and-vfx]] — the full Godot shader and VFX note
- [[unity-urp-look-and-psx]] — URP post-processing for the low-res look
- [[rbx-character-and-camera]] — Roblox camera shake and head bob

## Sources
- docs.unity.com Cinemachine 3 page (core-package note only); other API names from memory, unverified
- Godot `Environment` and `Camera3D` names from memory, unverified
