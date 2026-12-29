---
description: 'Techniques for low-res, dithered, PSX/Buckshot-Roulette-style dark game art: texture rules, shader effects, lighting, palettes. Read before making art, characters, rooms, props or HUD for a dark low-res game.'
tags: [design-art]
updated: 2026-12-03
---
# Moody game art (PSX / Buckshot Roulette look)

## Recommendations
- For a look close to Buckshot Roulette (Godot, low-res, grim, dim), build to the settings below, then look at an in-engine screenshot, not the Blender viewport.
- Keep art low-fi on purpose: low-poly, tiny textures, no filtering, heavy shadow.

## How-to / examples
### Settings from the Godot PSX style demo (MIT)
- Internal resolution low: 256x240, 320x240 or 512x240 historically; for widescreen use 16:9 at a similar height.
- Textures: as small as possible, filtering OFF, mip-maps OFF, posterize to a depth of 15 or 16 before import.
- Geometry: very low-poly, smooth shading, add edge loops where textures distort.
- Lighting: simple; white ambient + vertex colors to fake lighting. Fog to cut draw distance. Additive blending over transparent blending.
- Effects available there: vertex snapping, affine ("wobbly") texture mapping, limited color depth, hardware-style dithering against banding, chrome-like metal, billboard sprites.
- A global `precision_multiplier` shader parameter (>0, <=1) controls the snapping/affine precision.

### Buckshot Roulette look: what is confirmed
- Built by one developer (Mike Klubnika) in Godot. Blender for 3D models; Paint.NET and Texture Ripper for textures (80.lv time-lapse article).
- One secondary article (foro3d, editorial, no shader code or values) lists: 64x64 px textures, flat shading, nearest-neighbor texture filter in Godot, post-process chromatic aberration, heavy vignette, flickering static at screen edges (CRT feel), grime/grain filter on every frame, dim lighting. Treat as direction, tune by eye.

### Lighting
- Low-key: mostly shadow, one strong key light, optional weak fill; high key-to-fill ratio (e.g. 8:1) gives stark silhouettes and unease. Useful for a lone lamp over a table.

### Dithering
- Ordered (Bayer): fixed matrix, cross-hatch pattern, stable frame to frame so it suits animation and live shaders.
- Error diffusion (Floyd-Steinberg): finer grain, more faithful to the source, use for baking still textures (it is not frame-independent, so ordered is the safer pick for live shaders).
- Palette: pick a fixed palette from Lospec (filter by exact color count) and quantize textures to it ([[design-art-resources]]).

## Gotchas
- No primary Klubnika devlog on the shader chain was found; do not claim exact Buckshot settings.
- Wikipedia's Buckshot page does not describe the art style; it only lists Half-Life, Silent Hill and Postal 2 as inspirations. Horror-casino mood references beyond that are not sourced here.

## Related
- [[moody-3d-look-godot]] — the Godot viewport and shader setup for this look
- [[style-catalog]] — PSX/low-poly traits and accessibility risks
- [[real-art-routes]] — Krita and Blender routes for making the textures
- [[color-perception-and-contrast]] — keeping dark scenes readable

## Sources
- https://github.com/MenacingMecha/godot-psx-style-demo (read)
- https://80.lv/articles/buckshot-roulette-creator-shows-entire-development-time-lapse (read)
- https://foro3d.com/en/2026/mayo/como-buckshot-roulette-recrea-el-terror-industrial-de-los-90-en-godot.html (read; secondary)
- https://en.wikipedia.org/wiki/Buckshot_Roulette (read)
- https://en.wikipedia.org/wiki/Dither (read)
- https://en.wikipedia.org/wiki/Low-key_lighting (read)
