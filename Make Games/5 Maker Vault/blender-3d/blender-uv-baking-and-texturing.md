---
description: 'UVs, texel density, baking high-poly detail into normal/AO/vertex-color for game meshes, pixel textures with nearest filtering, and how Blender materials survive export, with a bpy bake script verified on Blender 5.1.2. Read before unwrapping, baking or texturing any game asset, or when a model looks right in Blender and wrong in the engine.'
tags: [blender-3d]
updated: 2026-12-03
---
# UVs, baking and texturing for games

The bake script below ran headless on Blender 5.1.2. Shader look lives in [[moody-3d-look-godot]]; palette and dither rules in [[moody-game-art]].

## Recommendations
- Clean UVs, no overlaps unless deliberately mirrored. For the pixel look: small textures with **Closest** interpolation.
- Procedural Blender shaders (noise, Voronoi, pores, fabric) do **not** export; a GLB will not match the Cycles renders. Anything meant for an engine must be **baked to image textures or vertex colors** first.
- Look nodes up by type, never by name; never hardcode enum identifiers (Blender MCP rules).
- Textures for the moody look are authored tiny (64-128 px) and shown nearest-filtered ([[moody-3d-look-godot]]); do not ship hi-res textures that a mood shader then downsamples.

## How-to / examples
### Texel density
Texel density = texture pixels per meter of surface. Keep it **uniform across a project** for a consistent look; raise it on assets close to camera (Crytek docs: most assets near 512 texels/m, hero assets higher; Modo docs for the definition). Engines have limited memory, so use the lowest density that still looks right.
For the PSX look the target is deliberately low and visible, so pick one density, apply it to every asset, and let big surfaces tile.
```python
# measure: pixels per meter for one object (UV area vs surface area)
import bpy, bmesh
def texel_density(ob, tex_px):
    bm = bmesh.new(); bm.from_mesh(ob.data)
    uv = bm.loops.layers.uv.active
    area3d = sum(f.calc_area() for f in bm.faces) * (ob.scale.x * ob.scale.y)   # apply scale first for real use
    area_uv = 0.0
    for f in bm.faces:
        pts = [l[uv].uv for l in f.loops]
        area_uv += abs(sum(pts[i].x*pts[(i+1)%len(pts)].y - pts[(i+1)%len(pts)].x*pts[i].y for i in range(len(pts)))) / 2
    bm.free()
    return (area_uv / area3d) ** 0.5 * tex_px      # px per meter (scale applied, 1 unit = 1 m)
```
(my sketch, not battle-tested; apply scale before measuring and compare relative values between assets.)

### Unwrap and pack
```python
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=0.02)   # radians; props verified in 5.1.2
bpy.ops.uv.pack_islands(margin=0.01)
bpy.ops.object.mode_set(mode="OBJECT")
```
- Put UV seams on every hard edge you want to keep hard for a tangent-space normal bake (Polycount: split the UVs wherever vertex normals are split).
- Leave padding between islands. The bake margin (below) must be smaller than the gap, and at 64 px a 4 px margin eats 6 percent of the width.
- Atlas: one material and one texture per prop family cuts draw calls. Roblox allows **one material per mesh** and UVs must stay inside 0 to 1 on a single UV set.

### Bake high to low (normal map)
Manual: baking needs a UV map and an **active Image Texture node** (or Color Attribute) as the target; Cycles uses the render settings (samples) for baking. Selected-to-active casts rays from the low-poly inward to the high-poly; use **Cage Extrusion** (or a Cage Object) or **Max Ray Distance** when the high-poly is not fully inside the low-poly. Normal space **Tangent** is the default and the right choice for animated objects.
```python
import bpy
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.samples = 32          # CPU is fine for 256 px
low, high = bpy.data.objects["rock_low"], bpy.data.objects["rock_high"]
img = bpy.data.images.new("rock_n", 256, 256, alpha=False)
img.colorspace_settings.name = "Non-Color"                    # normal maps are data
mat = low.active_material
node = mat.node_tree.nodes.new("ShaderNodeTexImage")
node.image = img; node.interpolation = "Closest"
mat.node_tree.nodes.active = node                             # the bake target must be ACTIVE
for o in bpy.context.view_layer.objects: o.select_set(False)
high.select_set(True); low.select_set(True)
bpy.context.view_layer.objects.active = low                   # active = the low-poly
bpy.ops.object.bake(type="NORMAL", use_selected_to_active=True,
                    cage_extrusion=0.1, max_ray_distance=0.0,
                    margin=4, margin_type="EXTEND",
                    normal_space="TANGENT", target="IMAGE_TEXTURES")
img.filepath_raw = "//textures/rock_n.png"; img.file_format = "PNG"; img.save()
```
Ran on 5.1.2: a 256 px bake of an icosphere pair produced a non-flat PNG (red channel range about 0.21 to 0.79). Other bake types (identifiers read from 5.1.2): `COMBINED, AO, SHADOW, POSITION, NORMAL, UV, ROUGHNESS, EMIT, ENVIRONMENT, DIFFUSE, GLOSSY, TRANSMISSION`. Bake AO into vertex colors with `target="VERTEX_COLORS"` ([[blender-lowpoly-and-psx-modeling]]).
- **Triangulate the low-poly before baking** (and export), or the normal-mapped light zig-zags (Polycount).
- Blender bakes the standard OpenGL-style tangent normal (swizzle +X +Y +Z default). glTF specifies tangent-space, +Y up; Roblox accepts "OpenGL, tangent space only". If a normal map looks inverted in some engine, flip the green channel (swizzle `normal_g="NEG_Y"`) rather than repainting; read the enum first.

### Make the material exportable (glTF)
The exporter reads a **Principled BSDF** and recognizes:
- Base Color from the input, an Image Texture, an RGB node or an Ambient Occlusion node's color.
- Metallic/Roughness: glTF packs **roughness in G, metallic in B** of one image; feed a Separate Color node (G to Roughness, B to Metallic) with the Image Texture set to Non-Color and the exporter copies the image as is.
- Normal: Image Texture to **Normal Map node (Tangent Space)** to the BSDF Normal input.
- Emission via an Image Texture; emissive above 1.0 uses KHR_materials_emissive_strength.
- No arrangement of nodes exports baked AO as a separate glTF channel, so multiply AO into the base color texture when baking.
- Images must be PNG or JPEG for glTF; other formats are converted, which slows export.
- If the manual's arrangements are not enough, a custom node group named **glTF Material Output** is recognized for extra sockets.

### Pixel textures
- Image Texture node `interpolation = "Closest"` (enum: Linear, Closest, Cubic, Smart). The glTF exporter turns Closest into sampler magFilter NEAREST / minFilter NEAREST_MIPMAP_NEAREST (read from the 5.1.2 exporter source), and Godot's glTF importer copies the sampler filter into the material's texture filter (read from godot `gltf_document.cpp`, master branch; confirm in the version you ship).
- Paint in Krita or Paint.NET, then quantize to a Lospec palette ([[design-art-resources]], [[real-art-routes]]). Buckshot Roulette's confirmed pipeline: Blender models, Paint.NET and Texture Ripper textures ([[moody-game-art]]).
- Turn mipmaps off in the engine's texture import for a hard pixel look; nearest minFilter with mipmaps still blends levels at distance.

## Gotchas
- Bake produces nothing if the material has no Image Texture node that is **both active and selected** (manual). Nothing is raised; check the image.
- Colorspace: color textures sRGB, normal/roughness/metallic maps Non-Color. A wrong space looks like washed-out or bumpy-wrong shading.
- Rays missing the high-poly leave black or flat patches: raise cage extrusion or max ray distance.
- Smooth-shaded low-poly needs matching UV seams on hard edges, otherwise a visible seam line in the bake.
- Backface culling off (Blender default) makes glTF/Godot materials double-sided, which costs performance and shows dark backface triangles; set `mat.use_backface_culling = True` before export (Godot docs).
- Large texture, tiny object is waste; Roblox's guide is 256 px per 2x2x2 studs (64-128 px at 1x1x1, max 1024 px at 8x8x8).
- Trim sheets (shared strip texture reused across modular pieces) and per-asset atlases are standard, but no source was read for them here: unverified.
- Blender 5.x removed compositor `scene.node_tree` (use `scene.compositing_node_group`); relevant if a script post-processes bakes in the compositor.

## Related
- [[blender-lowpoly-and-psx-modeling]] — the low mesh you bake onto
- [[blender-export-to-engines]] — what each engine does with these textures
- [[blender-bpy-scripting-cheatsheet]] — running bakes headless
- [[moody-game-art]] — texture size, dither and palette rules
- [[real-art-routes]] — Krita and Blender routes for texture art
- [[moody-3d-look-godot]] — nearest-filter pixel textures for the look

## Sources
All checked 2026-12-03.
- https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/render/cycles/baking.rst (setup, selected-to-active, cage, margin, tangent normals)
- https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html (material export rules; page header read "Blender 5.3 Manual", i.e. the dev docs)
- https://create.roblox.com/docs/en-us/art/modeling/texture-specifications.md (one material per mesh, UV 0 to 1, size guide, OpenGL tangent normals)
- http://wiki.polycount.com/wiki/Normal_Map (UV splits at hard edges, triangulate before bake)
- https://learn.foundry.com/modo/Content/help/pages/uving/texel_density.html and https://www.cryengine.com/docs/static/engines/cryengine-5/categories/23756816/pages/25535458 (texel density; surfaced by search, snippets only, not opened)
- Blender 5.1.2 exporter source `io_scene_gltf2/blender/exp/sampler.py`; headless bake test (2026-12-03)
- https://raw.githubusercontent.com/godotengine/godot/master/modules/gltf/gltf_document.cpp (importer reads sampler filter)
