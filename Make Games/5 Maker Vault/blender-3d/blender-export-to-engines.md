---
description: 'Exact export settings and import hints for getting Blender 5.x assets into Godot 4 (glTF, -col/-vcol/loop suffixes), Unity (FBX axis and scale), Roblox (FBX, 20k triangles, one material) and Minecraft Java via Blockbench (size and rotation limits by version). Read before exporting any model, or when a model arrives rotated, scaled, dark or without collision.'
tags: [blender-3d]
updated: 2026-12-03
---
# Export from Blender to Godot, Unity, Roblox and Minecraft

Property names and defaults below were read from Blender 5.1.2 headless. Prep work (apply scale, triangulate, textures) is in [[blender-lowpoly-and-psx-modeling]] and [[blender-uv-baking-and-texturing]].

## Recommendations
- Godot: **`.glb` (glTF 2.0)**. Unity: `.fbx`. Check afterward that the file opens and has the expected scale.
- Origin at the base, 1 unit = 1 m, rotation and scale applied, objects named clearly.
- Export by script from a project file so settings never drift ([[blender-bpy-scripting-cheatsheet]]).
- Decide the engine's own lights; do not rely on exported ones (Godot docs advise designing lighting in the engine).

## How-to / examples
### Godot 4 (glTF)
Godot docs recommend **glTF 2.0** (`.glb` is smaller, embeds textures; `.gltf` + `.bin` + textures suits version control). Direct `.blend` import works (needs Blender 3.0+, 3.5+ recommended, an official build, path set in Editor Settings; internally it converts to glTF; every teammate and CI machine needs Blender), so prefer exporting `.glb` and committing it.
```python
import bpy
bpy.ops.export_scene.gltf(
    filepath=out_path, export_format="GLB",
    use_selection=True,            # or export a collection
    export_apply=True,             # apply modifiers (Triangulate, Mirror...)
    export_yup=True,               # glTF +Y up (Blender converts)
    export_materials="EXPORT",     # PLACEHOLDER / VIEWPORT / NONE also exist
    export_image_format="AUTO",    # enum: AUTO, JPEG, WEBP, NONE (AUTO writes PNG)
    export_animation_mode="ACTIONS",
    export_def_bones=True,         # deform bones only
    export_extras=False)           # custom props as glTF extras if you need hints
```
(this exact call and the FBX call below ran headless on 5.1.2 and wrote files.)

**Axes:** Godot is right-handed, Y-up, camera looks down -Z. An asset's front is +Z in Godot, so in Blender the front faces **-Y**. Use `look_at(..., use_model_front=true)` for oriented assets (Godot docs).

**Import hints** (node or animation names, separators `-`, `$` or `_`, case-insensitive):
| Suffix | Result |
|---|---|
| `-col` | mesh gets a child static body with a triangle-mesh shape (accurate, slow) |
| `-convcol` | same with a convex shape |
| `-colonly` | mesh removed, static collision body kept (use for invisible walls) |
| `-convcolonly` | convex collision only |
| `-occ` / `-occonly` | occluder from the mesh (keep mesh / replace mesh) |
| `-navmesh` | mesh becomes a navigation mesh, original removed |
| `-rigid`, `-vehicle`, `-wheel` | RigidBody3D / VehicleBody3D / VehicleWheel3D |
| `-noimp` | node or animation is dropped at import |
| `loop`, `cycle` in an animation name | imported with the loop flag (no hyphen needed) |
| `-alpha` on a **material** | alpha transparency mode |
| `-vcol` on a **material** | albedo from vertex color + sRGB vertex color flag (the PSX vertex-light route) |
Example: a room `casino_floor` with a sibling `casino_floor_walls-colonly` (a hidden box mesh) and `table-convcol`.
- Import options worth knowing: **Root Scale / Apply Root Scale**, **Ensure Tangents**, **Generate LODs**, **Create Shadow Meshes**, **Light Baking: Static Lightmaps** (generates UV2), **Import as Animation Library**, an **import script** (`EditorScenePostImport`) to post-process every import. Turn off LOD/tangent generation to cut import time and file size when unused.
- Godot 4.3+ imports `.fbx` with ufbx by default; OBJ has no skinning, animation or PBR.
- Backface culling off in Blender (default) imports as cull-disabled material in Godot and can hurt performance: tick Backface Culling on the Blender material first.

### Unity (FBX)
Unity recommends exporting **FBX** over direct `.blend` import (the `.blend` path requires Blender installed and goes through FBX internally). Defaults in Blender 5.1.2's FBX exporter: `axis_forward=-Z`, `axis_up=Y`, `apply_unit_scale=True`, `apply_scale_options=FBX_SCALE_NONE`, `bake_space_transform=False` (labeled experimental), `add_leaf_bones=True`, `use_tspace=False`, `mesh_smooth_type=OFF`.
```python
bpy.ops.export_scene.fbx(
    filepath=out_path, use_selection=True,
    object_types={"MESH", "ARMATURE"},
    apply_scale_options="FBX_SCALE_UNITS",   # Roblox docs use this; Unity forums split between it and ALL
    axis_forward="-Z", axis_up="Y",
    use_mesh_modifiers=True,
    mesh_smooth_type="FACE",                 # write smoothing so Unity does not recompute wrong
    use_tspace=True,                         # tangents if you ship normal maps
    add_leaf_bones=False,                    # extra end bones clutter the rig
    bake_anim=False)                         # True only when exporting animation
```
- The rotation/scale advice online conflicts (forum threads across Blender 2.77 to 4.x). **The reliable check is a test cube:** export a 1 m cube and a character with a known height, import, and confirm the transform reads rotation 0 and the size is 1 unit per meter. Do this once per Blender or Unity upgrade and write the working settings into the project.
- Unity side (docs): Unity's physics expects 1 m = 1 unit in the imported file; **Convert Units** converts the file's unit scale; **Bake Axis Conversion** bakes the axis fix into the data, otherwise Unity compensates on the root transform. **Read/Write** defaults to disabled (saves memory; enable only for scripts, MeshColliders built at runtime, particle shape). **Optimize Mesh** defaults to Everything. **Normals** default Import, **Tangents** Calculate Mikktspace when Normals is Calculate.
- Older Unity docs listed default file scale 1 for `.blend` vs 0.01 for `.fbx`; verify in the current version before trusting.

### Roblox (FBX, strict)
Roblox's export page: **FBX**, Path Mode **Copy** with **Embed Textures**, Apply Scalings **FBX Unit Scale**, **Add Leaf Bones off**, **Bake Animation off** unless exporting animation. Limits: **20,000 triangles per mesh**, **one material per mesh**, **4 bone influences**, frozen bones, **single UV set inside 0 to 1**, textures `.png .jpg .tga .bmp`, max 4096 px (UV section lists 1024), normal map OpenGL tangent space only, mesh watertight with volume. Over the triangle limit Studio decimates for you, badly. More: [[performance]].
- Cages for layered clothing are named `<mesh>_InnerCage` / `_OuterCage`; do not delete cage vertices or edit their UVs.

### Minecraft Java via Blockbench
Blockbench formats: **Java Block/Item** (json; the only one with parent models; 3x3x3 block size cap), **Generic Model** (unlimited size, animation), Bedrock, Modded Entity, GeckoLib. Blockbench exports `.obj`, `.gltf` and `.bbmodel` for every format.
Rules for Java block/item JSON (Minecraft Wiki, read 2026-12-03):
- Element `from` / `to` must be between **-16 and 32** (hence 3x3x3 blocks).
- Rotation: originally one axis in 22.5-degree steps; from **1.21.6 (25w16a)** no longer limited to multiples of 22.5; multi-axis rotation arrived in **1.21.11 (25w46a)**. For mods targeting Fabric **1.21.1** ([[fabric-1-21-1-essentials]]), stay on single-axis 22.5 multiples.
- `texture_size` and element `name` are Blockbench-only; the game ignores them. `light_emission` 0 to 15. `cullface` hides a face when a block touches that side. `builtin/entity` only works for chests, ender chests, heads, shields, banners, tridents.
- Pipeline: model in Blockbench, hand-draw 16 px textures there, export JSON, put under `assets/<modid>/models/...`. Blender is for reference or for non-Minecraft output; a Blender high-poly does not go into a Java block model.

## Gotchas
- **Opened `.blend` + build in the same MCP call breaks glTF export** ("Context has no attribute active_object"): open in one call, build/export in the next (a known trap).
- Dark triangles after export = backfaces on a double-sided material; set backface culling so glTF writes doubleSided false.
- Pose or shape-key state at export becomes the rest pose; reset first. Mesh must not be deformed by bones at export (Godot docs).
- Always **apply object scale** before export or collisions, bones and Godot's editor selection all misbehave (Godot docs).
- A scene with a non-1.0 metric unit scale (for example 0.5) exports GLBs that import at the wrong size (about double in that case). Keep scene unit scale 1.0 for new assets.
- Godot's `.glb` import carries Blender materials only as far as glTF represents them (Principled BSDF); procedural shaders do not survive ([[blender-uv-baking-and-texturing]]).
- `Material.use_nodes` is deprecated in 5.1.2 (removed in 6.0 per the warning) but still required by older tool code.

## Defaults
- Godot gets `.glb`; Unity gets `.fbx`. Roblox and Minecraft pipelines are covered in their sections above.

## Related
- [[blender-uv-baking-and-texturing]] — make materials exportable first
- [[blender-rigging-and-animation-export]] — export clips and skins
- [[godot4-patterns]] — Godot-side scene and node habits
- [[godot-to-unity-map]] — the engine port these exports feed
- [[performance]] — Roblox runtime performance after import
- [[math-vectors-and-transforms]] — handedness and coordinate systems behind axis flips
- [[unity-6-project-setup]] — import settings on the Unity side

## Sources
All checked 2026-12-03.
- https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.html (suffix hints, fetched)
- https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html (glTF recommended, .blend, FBX, backface culling)
- https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/importing_3d_scenes/model_export_considerations.rst (axes, triangulate, apply transform, rest pose)
- https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.rst (import options, animation library, import script)
- https://create.roblox.com/docs/en-us/art/modeling/export-requirements.md and .../specifications.md and .../texture-specifications.md
- https://docs.unity.com/en-us/engine/current/manual/assets-and-media/asset-types/models/importing/fbximporter-model (importer options)
- https://docs.unity3d.com/Manual/HOWTO-ImportObjectsFrom3DApps.html (FBX over .blend; read via search summary only)
- https://discussions.unity.com/t/blender-fbx-export-settings/661419 and https://www.katsbits.com/codex/unity-blender-fbx-scale (forum advice, conflicting; search snippets only)
- https://minecraft.wiki/w/Model and https://www.blockbench.net/wiki/blockbench/formats
- Headless introspection of Blender 5.1.2 FBX and glTF operators
