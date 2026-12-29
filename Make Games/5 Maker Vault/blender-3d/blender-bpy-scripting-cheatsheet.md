---
description: 'bpy patterns an agent needs for Blender 5.x: running headless (blender -b -P), version-safe node and enum lookups, batch apply-transform without selection state, stats, export and bake in scripts, the Blender MCP traps, and what broke in 5.0 (actions, compositor, use_nodes). Read before writing or debugging any Blender script or MCP call.'
tags: [blender-3d]
updated: 2026-12-03
---
# bpy scripting cheatsheet (Blender 5.1.2)

Everything here ran on Blender 5.1.2 headless unless marked otherwise. Companion notes: [[blender-uv-baking-and-texturing]], [[blender-export-to-engines]], [[blender-rigging-and-animation-export]].

## Recommendations
- **Rebuildable from a script file in the project**, with a fixed random seed, not hand state in a `.blend`. A good layout: `scripts\build_asset.py` builds, `finish_asset.py` renders and exports, `verify_export.py` re-imports the GLB and checks it, `export_verification.json` records the result.
- Scripts are complete, commented, in clear steps (scene, geometry, materials, rig, animation, lights, render).
- Look nodes up **by type**, never by name; never hardcode enum identifiers, read them (Blender MCP rules, localized names).
- Read the Blender version first (`get_addon_status`) instead of asking; say in the report how it was verified. Do not touch a running Blender session for experiments: test in a separate `blender -b` process.
- Color goes on **shader node inputs**; `material.diffuse_color` only affects the viewport.

## How-to / examples
### Headless
```powershell
# Windows, from the project root. Script args go after "--".
& 'C:\Program Files\Blender Foundation\Blender 5.1\blender.exe' -b --factory-startup --python-exit-code 1 -P .\scripts\build.py -- --out .\exports\prop.glb
# open a file, run a script on it:
& 'C:\Program Files\Blender Foundation\Blender 5.1\blender.exe' -b .\prop.blend -P .\scripts\export.py
```
- `-b` background; `-P` run Python file; `--python-expr` one-liner; `--python-exit-code <0-255>` sets the process exit code when the script raises (otherwise the exit code is 0 and CI/verify scripts pass on a failed build). `--factory-startup` ignores the user's prefs and add-ons.
- Render args `-f` / `-a` must be the **last** arguments (manual): `blender -b file.blend -o //out_ -F PNG -f 1`.
- Parse your args: `argv = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []` (verified: Blender leaves everything after `--` untouched).
- `bpy.app.background` is True headless; `bpy.app.tempdir` is a safe scratch dir.
- Add-ons are off with `--factory-startup` unless core ones (glTF, FBX, Cycles were enabled; Rigify was not): `bpy.ops.preferences.addon_enable(module="rigify")`.

### Start clean, build with the data API
```python
import bpy, bmesh
bpy.ops.wm.read_factory_settings(use_empty=True)       # empty scene (do not run inside a live session)
me = bpy.data.meshes.new("crate_mesh")
bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(me); bm.free()
ob = bpy.data.objects.new("crate", me)
col = bpy.data.collections.new("props")
bpy.context.scene.collection.children.link(col); col.objects.link(ob)
```
Prefer `bpy.data` + `bmesh` over `bpy.ops`: ops depend on context (active object, mode, area) and fail headless or from the MCP.

### Batch apply transforms without selection state
```python
for o in (o for o in bpy.data.objects if o.type == "MESH"):
    with bpy.context.temp_override(object=o, active_object=o,
                                   selected_objects=[o], selected_editable_objects=[o]):
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
```
Verified: a scale of 2 became scale 1 with the cube's half-width 1.0. Do this before export and before baking.

### Find things by type
```python
bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
bsdf.inputs["Base Color"].default_value = (0.8, 0.1, 0.1, 1)
bsdf.inputs["Roughness"].default_value = 0.9
tex = next((n for n in mat.node_tree.nodes if n.type == "TEX_IMAGE"), None)
modes = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]   # may under-report
try: scene.render.engine = "CYCLES"
except TypeError as e: print(e)        # the message lists valid values
```
Input names (`"Base Color"`, `"Roughness"`) are the stable lookup for Principled BSDF in 5.1.2.

### Stats and sanity checks
```python
dg = bpy.context.evaluated_depsgraph_get()
ev = ob.evaluated_get(dg); m = ev.to_mesh(); m.calc_loop_triangles()
tris = len(m.loop_triangles); ev.to_mesh_clear()      # evaluated = after modifiers; this is what exports
bbox_h = max(v.co.z for v in m.vertices) - min(v.co.z for v in m.vertices)   # meters when scale is applied
```
Report tris, bounds and file path after every export ([[blender-lowpoly-and-psx-modeling]] says why tris, not polygons).

### Export and bake from a script
See [[blender-export-to-engines]] (glTF and FBX calls that wrote files on 5.1.2) and [[blender-uv-baking-and-texturing]] (normal bake that produced a non-flat PNG). Blender 5.1.2 also has collection exporters (`bpy.ops.collection.exporter_add`, `bpy.ops.wm.collection_export_all` exist); semantics were not read in this pass.

### Verify what you exported
Re-import in a fresh scene and compare, as a `verify_export.py` script would (mesh count, triangle count, finite bounds, armature present or not). A verify that cannot fail is worse than none: make it assert counts, bounds and animation names, and give the process a non-zero exit code (`--python-exit-code`).

## Gotchas
- **Blender MCP: `open_mainfile` and a build in the same call** breaks glTF export ("Context has no attribute active_object"); open in one call, build in the next (seen in practice).
- **Pose carries into a bake**: constraints that mix BEFORE add to whatever pose is left; reset the pose before each bake (proven).
- A light placed behind the plane of the faces it should light lights nothing (proven).
- `look` after every major step with a small `max_size`, and again at the engine's real camera.
- **5.0 breaking changes** (Blender 5.0 Python API change log): `Action.fcurves`, `groups`, `id_root` removed; read curves through `bpy_extras.anim_utils.action_get_channelbag_for_slot(action, slot).fcurves` (verified in 5.1.2). `scene.node_tree` (compositor) removed; use `scene.compositing_node_group`; the Composite node was removed (use Group Output). Per search summaries; the compositor change was not run here.
- `Material.use_nodes` gives a DeprecationWarning in 5.1.2 ("expected to be removed in Blender 6.0"). New materials already have a node tree, so avoid depending on it.
- `mesh.use_auto_smooth` is gone since 4.1; use `shade_smooth(keep_sharp_edges=True)` or `shade_smooth_by_angle` ([[blender-lowpoly-and-psx-modeling]]).
- Operators that need UI context (`bpy.ops.view3d.*`, many `mesh.*` in edit mode) fail headless; switch to bmesh or the data API.
- Modifiers are evaluated lazily: apply or read `evaluated_get` before counting or exporting.
- Never `generate_3d`, AI image tools or library imports unless exactly that was asked for (or plan B of [[blender-clay-from-reference]] applies); imported/generated models arrive at arbitrary scale, so size them from `world_bounding_box`.
- Renders and big bakes: warn about viewport faces and bake time first, use Simplify or lower samples for tests.

## Related
- [[blender-export-to-engines]] — settings these scripts call
- [[blender-uv-baking-and-texturing]] — bake and material scripts
- [[blender-rigging-and-animation-export]] — Rigify, NLA and weights scripts
- [[coding-resources]] — general coding reference links
- [[windows-gotchas]] — PowerShell quoting and path habits on Windows

## Sources
All checked 2026-12-03.
- https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/advanced/command_line/arguments.rst (-b, -P, --python-exit-code, -f/-a last)
- https://docs.blender.org/api/5.0/change_log.html (Action and compositor removals; surfaced by search, not opened in full)
- https://developer.blender.org/docs/release_notes/5.0/animation_rigging/ and .../5.1/python_api/ (release notes; surfaced by search)
- Headless runs on Blender 5.1.2 (`-b --factory-startup -P`) for every snippet marked verified
