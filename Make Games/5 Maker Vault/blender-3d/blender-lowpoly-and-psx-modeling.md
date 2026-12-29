---
description: 'How to model game-ready low-poly and PSX-style meshes in Blender 5.x: what to count (vertices, not just triangles), where budgets are sourced, topology for deformation, shading/normals, vertex-color lighting, and why a multi-million-triangle render master is not a shippable game mesh. Read before modeling any prop, room or character for a game.'
tags: [blender-3d]
updated: 2026-12-03
---
# Low-poly and PSX modeling in Blender

Every API name below was checked against Blender **5.1.2** headless. Style target and engine setup live in [[moody-3d-look-godot]] and [[moody-game-art]]; this note is the Blender side.

## Recommendations
- **Hand-authored by script, no generation.** No `generate_3d`, AI image tools or Poly Haven/Sketchfab/Poly Pizza imports unless that exact thing is requested. See [[blender-free-asset-sources]] for when it is, and [[blender-clay-from-reference]] for modeling from a picture.
- **Real scale, sane origin.** 1 Blender unit = 1 m, origin at the base or pivot, rotation and scale applied before export. Godot is Y-up, glTF faces +Z; in Blender the front of an asset is -Y ([[blender-export-to-engines]]).
- **Game assets ship the budgeted mesh.** Sculpt or detail high, bake down, keep the high-poly in the `.blend`. Never ship millions of faces into a game.
- **Judge in the engine at the real camera**, not in the Blender viewport ([[moody-game-art]]).
- Name everything: objects, materials, bones, collections (`chip_red_01`).

## How-to / examples
### Budgets: what is actually sourced
There is no universal number, and none is invented here.
- Polycount wiki: a game model runs "anywhere from 2 triangles for a billboard, to 40,000+ triangles for a complex character"; the right figure comes from the lead artist/programmer for that asset.
- Roblox hard limit: **a mesh can not exceed 20,000 triangles**; Studio decimates anything over it ([[performance]] for the rest of Roblox perf).
- Vertex count matters more than triangle count. UV seams, hard/smooth edge splits and material changes all split vertices in-engine, so over-splitting UVs or smoothing groups raises real cost (Polycount "Polygon Count").
- Set the budget per project: pick the camera distance, build one hero asset, profile it in the engine, then derive the rest. For a game whose camera is mostly fixed at a table, so spend faces on what the camera sees (face, hands, cards, chips) and almost none on the back of anything.

**Example:** a character built for offline rendering can reach about 1.5M polygons (about 3M triangles) across hundreds of mesh objects, with no armature and procedural shaders that do not export to GLB. That is a **render master**, not a game asset. To use it in a game: retopologize to a budget, bake the look into textures ([[blender-uv-baking-and-texturing]]), rig it ([[blender-rigging-and-animation-export]]).

### Topology for things that bend
- Quads, with edge loops at joints (shoulders, elbows, knees, hips, mouth, eyes) so they deform; no n-gons on deforming parts (Roblox spec also asks for quads where possible and no n-gons).
- Geometry must be closed: no exposed holes or back faces, no zero-thickness meshes (Roblox spec; good habit everywhere).
- Spend loops where the silhouette or bend needs them; a flat panel never needs more than its corners.

### Triangulate on purpose
Godot docs: meshes with quads/n-gons get triangulated at import "but results may be unpredictable or incorrect"; triangulating before export is more consistent. Polycount: if the bake used a different triangle split than the engine, normal-mapped lighting zig-zags.
```python
import bpy
def add_triangulate(ob):
    m = ob.modifiers.new("Triangulate", "TRIANGULATE")
    m.quad_method = "BEAUTY"            # read the enum first if unsure
    m.min_vertices = 4
    m.keep_custom_normals = True        # property exists in 5.1.2
# then export with apply modifiers on (glTF: export_apply=True)
```

### Shading and normals (Blender 4.1+ / 5.x)
- The old Auto Smooth checkbox is gone (`mesh.use_auto_smooth` does not exist in 5.1.2). Use `bpy.ops.object.shade_smooth(keep_sharp_edges=True)`, `bpy.ops.object.shade_smooth_by_angle()` or `shade_auto_smooth`, plus marked sharp edges.
- PSX/low-poly flat look: `bpy.ops.object.shade_flat()`. Smooth on organic parts, flat on hard surfaces, decided per object.
- Every hard edge is a vertex split in-engine; mark only the edges that need it.

### PSX look, Blender side
Facts about the original hardware (Pikuma, "How to make PS1 graphics"): the GPU had no Z-buffer, interpolated textures **affinely** (no perspective correction, so big polygons close to camera warp), snapped vertices to integer screen pixels (jitter), and lit via **per-vertex colors** (Gouraud). Developers split large polygons to hide the warp.
- **Wobble, snap and affine mapping are done in the engine shader**, not in Blender ([[moody-3d-look-godot]] has the Godot shader). Blender's job is the data that look needs.
- Subdivide big flat surfaces a little (floor, table top) so affine warp and the snap shader do not tear them (the Godot note flags the same trap).
- **Bake lighting into vertex colors.** The manual lists *Active Color Attribute* as a bake target, so AO or light can go into the mesh instead of a lightmap:
```python
import bpy
ob = bpy.context.active_object
ob.data.color_attributes.new("Col", "BYTE_COLOR", "CORNER")
bpy.context.scene.render.engine = "CYCLES"   # baking is a Cycles operation
bpy.ops.object.bake(type="AO", target="VERTEX_COLORS")   # ran OK headless on 5.1.2; enums: IMAGE_TEXTURES, VERTEX_COLORS
```
  The manual calls this target "Active Color Attribute"; the identifier is `VERTEX_COLORS`. In Godot, name the material with the `-vcol` suffix so it imports with albedo-from-vertex-color and sRGB vertex color ([[blender-export-to-engines]]).
- Textures: tiny (64-128 px per the moody notes), `Closest` interpolation on the Image Texture node so Blender, glTF (sampler NEAREST) and Godot all agree ([[blender-uv-baking-and-texturing]]).
- Keep the model simple enough that the silhouette reads at the low render resolution (`stretch_shrink` 3-4 in the Godot note).

## Gotchas
- Blender shows polygons by default; switch Statistics to triangles, or check `len(mesh.loop_triangles)` after `mesh.calc_loop_triangles()`, because the engine counts triangles.
- Modifiers (Mirror, Bevel, Subdivision) do not count until applied. Export with apply-modifiers, then re-check the count in the engine.
- `Material.use_nodes` still works in 5.1.2 but raises a DeprecationWarning ("expected to be removed in Blender 6.0"); fine for now, do not build new tooling on it.
- A model with a shape-key-driven face and 160+ bones is not "low-poly" in cost; see the Rigify note in [[blender-rigging-and-animation-export]].
- No numbers for "PSX character budget" are cited here: Pikuma's article states none. Do not quote a PSX triangle limit without a source.
- A trim-sheet/modular kit (one shared texture and UV layout for many wall/trim pieces) is a standard way to keep a room cheap, but no primary source was read for it in this pass: treat the details as unverified until checked.

## Defaults
- A Buckshot-Roulette-style look is low-res, dim and PSX-ish; common engines for it are Godot and Unity.
- Hand-modelled assets keep a consistent style; treat auto-generated or imported 3D as a fallback.

## Related
- [[blender-uv-baking-and-texturing]] — texel density, baking the high-poly down, pixel textures
- [[blender-rigging-and-animation-export]] — rig and animate the low mesh
- [[blender-export-to-engines]] — get it into Godot, Unity, Roblox, Minecraft
- [[moody-3d-look-godot]] — the shader and viewport side of the PSX look
- [[moody-game-art]] — texture and palette rules for the same look

## Sources
All checked 2026-12-03.
- http://wiki.polycount.com/wiki/Polygon_Count (triangles vs polygons, vertex count, range 2 to 40,000+)
- http://wiki.polycount.com/wiki/Normal_Map (triangulate before baking)
- https://create.roblox.com/docs/en-us/art/modeling/specifications.md (20,000 triangle cap, 4 bones/vertex, watertight, quads)
- https://pikuma.com/blog/how-to-make-ps1-graphics (PS1 affine mapping, Gouraud, snapping, no Z-buffer)
- https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/importing_3d_scenes/model_export_considerations.rst (triangulate before export, axis convention)
- https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/render/cycles/baking.rst (Active Color Attribute bake target)
- Headless introspection of Blender 5.1.2 (operator/modifier property names, 2026-12-03)
