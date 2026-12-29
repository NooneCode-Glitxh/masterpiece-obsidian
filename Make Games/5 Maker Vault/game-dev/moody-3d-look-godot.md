---
description: 'Techniques for a dark, low-fi 3D look in Godot 4 (Buckshot Roulette-like mood): low-res render, nearest filtering, PSX vertex snap, fog, single-source lighting, dither and grain shaders, with verified property names. Read before building a moody 3D scene.'
tags: [game-dev, godot, rendering, style]
updated: 2026-12-03
---
# Moody low-fi 3D look in Godot 4

Techniques only. How Buckshot Roulette itself was made is **not** verified (the only article found, foro3d.com, is secondary and unconfirmed; no dev statement located), so nothing below claims to replicate it.

## Recommendations
- Build the mood from five levers, in this order of impact: **(1)** one dominant light source with hard falloff, **(2)** low render resolution, **(3)** short dark fog, **(4)** limited palette via dither/posterize, **(5)** grain. Add PSX wobble only if wanted.
- Low-res method: `SubViewportContainer` (`stretch = true`, `stretch_shrink = 3`-4) holding a `SubViewport`, container `texture_filter = TEXTURE_FILTER_NEAREST` for crisp pixels. Use `scaling_3d_scale` only if a soft (bilinear) upscale is acceptable.
- Keep UI outside the low-res viewport so text stays sharp (3D scaling doesn't touch 2D/UI).
- Renderer: Forward+ for desktop (FSR, SSAO, SSR only there). Compatibility renderer drops several glow options and SSR/SSIL/SDFGI; decide once and log it in the project file.
- Dark base: Environment `ambient_light_source` set away from the default sky (`AMBIENT_SOURCE_BG`) to color, with a near-black `ambient_light_color` (default is `Color(0,0,0)`), so unlit areas fall to black and the single light carries the room.
- Write shader tuning values as `uniform`s with `hint_range` so they can be tweaked live.

## How-to / examples
**Low-res render, two options (names checked against docs):**
```gdscript
# A) cheap, bilinear-only soft upscale (Viewport property; project setting Rendering > Scaling 3D > Scale)
get_viewport().scaling_3d_scale = 0.35        # <1.0 = faster; >1.0 = supersample

# B) crisp pixels: node setup
# SubViewportContainer  stretch=true  stretch_shrink=4  texture_filter=TEXTURE_FILTER_NEAREST
#   └ SubViewport  (own_world_3d only if you need a separate World3D)
#       └ 3D scene + Camera3D
# 1280x720 window with stretch_shrink=2 renders 640x360 (docs example).
```
`stretch_shrink` only works with `stretch = true`. Container `mouse_target` default false: input goes to Controls inside the SubViewport. SubViewports get input automatically only when their direct parent is a SubViewportContainer. `own_world_3d` gives a separate World3D (for 3D objects shown in 2D UI).
Mipmap bias with scaling: auto value is `log2f(min(scaling_3d_scale, 1.0)) + custom_texture_mipmap_bias` (Forward+/Mobile only); docs recommend manual values between -0.5 and 0.0, never positive.

**Fog** (Environment resource; defaults in brackets): `fog_enabled` [false], `fog_mode` [`FOG_MODE_EXPONENTIAL`; or `FOG_MODE_DEPTH`], `fog_light_color` [grey-blue], `fog_density` [0.01], `fog_depth_begin` [10.0], `fog_depth_end` [100.0], `fog_depth_curve` [1.0], `fog_height` [0.0]. For a small room, raise `fog_density` and pick a near-black warm/cold `fog_light_color` matching the key light. Fog can band at high density: dither (below) hides it. `volumetric_fog_enabled` [false] is separate and costs more.

**Single-source lighting:** one `SpotLight3D` or `OmniLight3D` with `shadow_enabled = true` (default false; "significant performance cost" per docs, so enable only on the key light). Keep `shadow_blur` near default 1.0 (high values grain and cost). `light_energy` default 1.0; fill with ambient only, no second shadow light. `distance_fade_shadow` can save cost on positional lights. Tonemap options: Linear (default), Reinhard, Filmic, ACES, AgX; `adjustment_enabled` + `adjustment_contrast`/`saturation` (default 1.0, applied after tonemapping) for grade.

**PSX vertex snap + optional affine (CC0, godotshaders.com "PS1/PSX Model"; Godot 4 spatial; trimmed):**
```glsl
shader_type spatial;
render_mode cull_disabled, shadows_disabled, specular_disabled, vertex_lighting;
uniform bool affine_mapping = false;
uniform sampler2D albedo : source_color, filter_nearest;
uniform float jitter : hint_range(0, 1) = 0.25;
uniform ivec2 resolution = ivec2(320, 240);
vec4 snap_to_position(vec4 p) {
	vec4 s = p;
	s.xyz = p.xyz / p.w;
	vec2 r = floor(vec2(resolution) * (1.0 - jitter));
	s.x = floor(r.x * s.x) / r.x;
	s.y = floor(r.y * s.y) / r.y;
	s.xyz *= p.w;
	return s;
}
void vertex() {
	vec4 s = snap_to_position(PROJECTION_MATRIX * MODELVIEW_MATRIX * vec4(VERTEX, 1.0));
	POSITION = s;
	if (affine_mapping) POSITION /= abs(POSITION.w);
}
void fragment() { ALBEDO = COLOR.rgb * texture(albedo, UV).rgb; }
```
`POSITION` written anywhere overrides clip-space position and skips projection (spatial shader docs). Set `resolution` to the same low-res size you render at.

**Dither / posterize post pass (my sketch, NOT run; confirm it compiles).** Put a full-rect `ColorRect` with this material on a `CanvasLayer` **inside the low-res SubViewport** so `FRAGCOORD` counts low-res pixels (a dither applied at window resolution on an upscaled image loses its pattern):
```glsl
shader_type canvas_item;
uniform sampler2D screen_tex : hint_screen_texture, filter_nearest, repeat_disable;
uniform int levels : hint_range(2, 16) = 6;
uniform float strength : hint_range(0.0, 1.0) = 1.0;
const float BAYER4[16] = float[16](0.,8.,2.,10., 12.,4.,14.,6., 3.,11.,1.,9., 15.,7.,13.,5.);
void fragment() {
	vec3 c = textureLod(screen_tex, SCREEN_UV, 0.0).rgb;
	ivec2 p = ivec2(FRAGCOORD.xy) % 4;
	float t = (BAYER4[p.y * 4 + p.x] + 0.5) / 16.0 - 0.5;
	float n = float(levels - 1);
	c = floor(c * n + 0.5 + t * strength) / n;
	COLOR = vec4(c, 1.0);
}
```
**Film grain (sketch, not run):** add to the same shader: `float g = fract(sin(dot(FRAGCOORD.xy + TIME * 60.0, vec2(12.9898, 78.233))) * 43758.5453); c += (g - 0.5) * 0.06;` before the dither (0.06 = starting amplitude, tune by eye).

## Gotchas
- `SCREEN_TEXTURE` is gone in Godot 4: use `uniform sampler2D x : hint_screen_texture`. Materials that use it count as transparent, so they don't appear in other materials' screen texture; the screen is captured once (3D: after opaque, before transparent), so transparent objects aren't in it. Instanced scenes using it may need a `BackBufferCopy`.
- `textureLod(..., 0.0)` with a non-mipmap filter is the normal read; non-zero LOD only blurs when the filter has mipmaps.
- `hint_depth_texture` is non-linear; convert with `INV_PROJECTION_MATRIX`.
- FSR 1.0/2.2 and FSR sharpness are Forward+ only; bilinear is the all-renderer fallback. FSR 2.2 ignores "Use TAA".
- Temporal effects (TAA) ghost on moving cards; prefer MSAA, or none at low res.
- A SubViewport re-created per frame is a perf trap; size once, keep few (same file).
- Nearest-filtered low-res + non-integer window scaling shimmers: keep the upscale factor an integer or accept bilinear.
- PSX snap on huge flat quads (table, walls) tears: subdivide big meshes or exclude them from the snap material.
- Shadow cost scales with shadowed lights: one shadowed key light plus unshadowed accents.
- Textures: author at low res (e.g. 64-128 px) and set `filter_nearest`; don't ship hi-res textures that get downsampled by a mood shader.
- Don't copy assets or shaders from commercial games; the techniques above are generic.

## Related
- [[moody-game-art]] — texture, palette and dither rules for the same look
- [[style-catalog]] — PSX/low-poly traits and accessibility risks
- [[godot4-patterns]] — general Godot rules for the viewport and shader code
- [[game-menus-and-hud]] — keeping the HUD sharp outside the low-res viewport
- [[unity-urp-look-and-psx]] — the same look built in Unity 6 URP
- [[blender-uv-baking-and-texturing]] — baking and texturing the low-fi assets

## Sources
- https://docs.godotengine.org/en/stable/tutorials/3d/resolution_scaling.html (404 on `/scaling_3d.html`; this is the right page)
- https://docs.godotengine.org/en/stable/tutorials/rendering/viewports.html
- https://docs.godotengine.org/en/stable/classes/class_subviewportcontainer.html
- https://docs.godotengine.org/en/stable/classes/class_canvasitem.html (`texture_filter`, `TEXTURE_FILTER_NEAREST` = 1)
- https://docs.godotengine.org/en/stable/classes/class_environment.html
- https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html
- https://docs.godotengine.org/en/stable/classes/class_light3d.html
- https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/spatial_shader.html
- https://docs.godotengine.org/en/stable/tutorials/shaders/screen-reading_shaders.html
- https://godotshaders.com/shader/ps1-psx-model/ (CC0 PSX shader)
- https://app.media.ccc.de/v/godotfest2025-less-is-more-modern-approaches-to-low-fi-visuals (talk abstract only: low-res dithered 3D with modern rendering; talk body not read)
- Listed by search, not read: MenacingMecha godot-psx-style-demo (GitHub), godotshaders dither, PSX Look Free addon.
