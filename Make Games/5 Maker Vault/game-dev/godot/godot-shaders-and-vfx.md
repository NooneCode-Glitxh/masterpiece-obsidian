---
description: 'Godot 4 shaders and VFX beyond the PSX/dither sketches: spatial and canvas_item essentials, uniform hints, instance and global uniforms, screen-reading and post-process routes (ColorRect, BackBufferCopy, CompositorEffect), GPUParticles3D settings and traps, stencil and shader baker notes. Read before writing a shader or particle effect.'
tags: [game-dev, godot, shaders, vfx]
updated: 2026-12-03
---
# Godot shaders and VFX

Mood shaders already here: PSX vertex snap, dither, grain, fog in [[moody-3d-look-godot]]. This note covers the mechanics around them. Snippets are my sketches, **not compiled** (not tested locally); run `godot --headless --path . --quit-after 120` and read the log for shader errors.

## Recommendations
- Tuning values as `uniform`s with `hint_range` so they can be tweaked live ([[moody-3d-look-godot]]).
- `canvas_item` shaders for UI and screen effects; keep `SubViewport`s few and sized once. Temporal effects (TAA) ghost on moving cards: prefer spatial AA/MSAA on desktop.
- Effects serve feel: same-frame response, rationed screen shake and flash ([[game-feel]]). Provide a toggle for flashing/motion effects ([[game-onboarding-and-accessibility]]).

## How-to / examples
**Pick the shader type.** `shader_type spatial` (3D materials), `canvas_item` (2D, UI, full-screen ColorRect), `particles`, `sky`, `fog` (the shading-language page names the last three but gives no syntax; read their pages when needed).

**Uniform hints that matter (shading language page).** `source_color` is **required** on color uniforms in Forward+/Mobile (optional in Compatibility), or colors come out wrong. `hint_range(min, max[, step])`, `hint_enum`. Default goes after the hint: `uniform vec4 tint : source_color = vec4(1.0);`
- `instance uniform`: per-`GeometryInstance3D` value without a new material (`set_instance_shader_parameter()`); no textures/arrays, about 16 per shader. Use for per-chip or per-card tint without material copies (keeps batching).
- `global uniform`: declare in Project Settings > Shader Globals **before** saving the shader, set with `RenderingServer.global_shader_parameter_set()`. Reading with `global_shader_parameter_get()` has a large penalty: keep the value on the GDScript side. Good for one global "heat"/"flash"/"fog tint" driving every material.
- `discard` disables depth-prepass benefit for that surface; alpha-scissor (`ALPHA_SCISSOR_THRESHOLD`) is the usual alternative for cutouts.
- Array index out of bounds crashes the shader and breaks rendering: clamp indices. Skip `lowp/mediump` on desktop.

**Spatial render modes (spatial shader page).** `unshaded`, `cull_disabled`, `shadows_disabled`, `specular_disabled`, `ambient_light_disabled`, `vertex_lighting`, `blend_add/mix/mul/sub/premul_alpha`, `depth_draw_opaque/always/never`, `depth_test_disabled`, `diffuse_toon`. Writing `ALPHA` moves the material to the transparent pipeline (sorted back to front, costlier); `EMISSION` may exceed 1.0 for glow. `TIME` wraps after 3600 s by default and ignores pausing.

**Emissive flicker (neon sign, candle) in a spatial material.**
```glsl
shader_type spatial;
render_mode unshaded, shadows_disabled;
uniform vec4 color : source_color = vec4(1.0, 0.45, 0.2, 1.0);
uniform float flicker : hint_range(0.0, 1.0) = 0.25;
instance uniform float phase : hint_range(0.0, 6.28) = 0.0;   // unique per sign
void fragment() {
	float n = 0.5 + 0.5 * sin(TIME * 23.0 + phase) * sin(TIME * 7.3 + phase * 1.7);
	ALBEDO = color.rgb * (1.0 - flicker * (1.0 - n));
}
```

**Vignette + tint (full-screen, canvas_item).** Put on a `ColorRect` (Full Rect, `mouse_filter = IGNORE`) under a `CanvasLayer`.
```glsl
shader_type canvas_item;
uniform sampler2D screen_tex : hint_screen_texture, repeat_disable, filter_nearest;
uniform float vignette : hint_range(0.0, 1.0) = 0.5;
uniform vec3 tint : source_color = vec3(1.0, 0.92, 0.85);
void fragment() {
	vec3 c = textureLod(screen_tex, SCREEN_UV, 0.0).rgb * tint;
	float d = distance(SCREEN_UV, vec2(0.5));
	c *= 1.0 - vignette * smoothstep(0.35, 0.85, d);
	COLOR = vec4(c, 1.0);
}
```

**Screen-reading rules (docs `screen-reading_shaders`, `custom_postprocessing`).**
- Declare `uniform sampler2D screen_tex : hint_screen_texture, repeat_disable, filter_nearest;` and read `textureLod(screen_tex, SCREEN_UV, 0.0)`. For blur use a mipmap filter, otherwise a nonzero LOD equals LOD 0.
- 2D: the first node using the hint triggers one full-screen copy and later nodes reuse it; overlapping shaders can look wrong; put a `BackBufferCopy` earlier in tree order to refresh it.
- 3D: the copy is taken after opaque and before transparent: **transparent objects are not in it**, and a material using the hint becomes transparent itself, so it is absent from other materials' screen textures.
- Depth: `hint_depth_texture`, non-linear, convert with `INV_PROJECTION_MATRIX`. Normal-roughness (`hint_normal_roughness_texture`): **Forward+ only**.
- Multi-pass post: stack `CanvasLayer` + `ColorRect` pairs; each reads the layer below. The ColorRect route cannot reach buffers Godot does not expose.
- For passes needing depth/normal buffers or custom compute: `CompositorEffect` (extends `Resource`, **experimental**, API may change): implement `_render_callback()` (runs on the rendering thread; do not store `render_data`), choose `effect_callback_type` (`PRE_OPAQUE`, `POST_OPAQUE`, `POST_SKY`, `PRE_TRANSPARENT`, `POST_TRANSPARENT`). `needs_normal_roughness` and `needs_separate_specular` are Forward+ only. I did not read the Compositor tutorial; treat as "know it exists" until a need arises. For a low-res card-table scene, the ColorRect route inside the low-res SubViewport is enough.

**GPUParticles3D (class page).** Set: `amount` (effective rate is amount x amount_ratio / lifetime), `lifetime`, `one_shot`, `explosiveness` (1 = all at once, for bursts like chip showers), `local_coords` (false = world), `fixed_fps` (default 30; `interpolate` smooths it), `preprocess`, `draw_order`, `visibility_aabb` (default 8 units cube).
- Changing `amount` **restarts** the system; vary with `amount_ratio` instead, but lowering the ratio does not save GPU cost (full allocation stays).
- `preprocess` is expensive and can crash a GPU if extreme: avoid large values.
- One-shot bursts: call `restart()` rather than setting `emitting = true` (one_shot can delay after `finished`); `finished` never fires when `one_shot` is off.
- Pop-in at screen edge: enlarge `visibility_aabb` (it is overridden if `custom_aabb` is set).
- `emit_particle()` not available on Compatibility. Trails need `trail_enabled` **and** the mesh material's particle-trail option.
- Spawn pooled: create effect instances once and `restart()`, because first-time instancing can cause a pipeline compile hitch ([[godot-3d-performance]]).
- Only `DRAW_ORDER_INDEX` supports motion vectors (helps TAA ghosting).

**Release-note items (check the notes before relying).** 4.5: stencil buffer support (meshes can write to a stencil buffer, e.g. see-through-wall effects), SMAA 1x, shader baker. 4.6: overhauled SSR with full/half res, glow now blends before tonemapping with Screen as the default mode (re-check your look after upgrading from 4.5), AgX gets `agx_white`/`agx_contrast`. 4.7: nearest-neighbor 3D scaling filter option (useful for the crisp low-res look without a SubViewportContainer; I did not test it), `AreaLight3D`, `GradientTexture2D` conic fill.

**PSX/low-fi shader sources.** godotshaders.com PS1/PSX Model (CC0, used in [[moody-3d-look-godot]]); `MenacingMecha/godot-psx-style-demo` (MIT, last push 2023-09-21, v2.3.0 2023-05-08, so Godot 4 compatibility must be tested). Visual shaders (`VisualShader` resource) not researched here.

## Gotchas
- Missing `source_color` makes colors look washed or dark in Forward+.
- A material using `hint_screen_texture` in 3D is treated as transparent: sorting and shadow behavior change.
- Moving full-screen effects onto `Window` resolution after you put them inside a low-res SubViewport changes `FRAGCOORD` scale (dither pattern size).
- `TIME` jitter after long sessions: 3600 s wrap makes sin-based effects jump once an hour unless the period divides evenly.
- Shader errors appear as `ERROR:`/`SHADER ERROR:` in the headless log; treat as failed build.

## Related
- [[moody-3d-look-godot]] — the PSX/dither/grain sketches and low-res setup
- [[godot-3d-performance]] — pipeline compilation hitches and shader baker
- [[godot-ui-and-themes]] — where canvas_item UI effects sit
- [[game-feel]] — how much flash/shake and when
- [[blender-lowpoly-and-psx-modeling]] — matching mesh style to the shader look
- [[gl-visual-by-engine]] — shake, particles and post across engines
- [[unity-urp-look-and-psx]] — the same effects in URP

## Sources
- https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/shading_language.html, spatial_shader.html (checked 2026-12-03)
- https://docs.godotengine.org/en/stable/tutorials/shaders/screen-reading_shaders.html, custom_postprocessing.html
- https://docs.godotengine.org/en/stable/classes/class_compositoreffect.html, class_gpuparticles3d.html
- https://godotengine.org/releases/4.5/ , /4.6/ , /4.7/
- https://github.com/MenacingMecha/godot-psx-style-demo (GitHub API, 2026-12-03)
