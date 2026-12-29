---
description: 'Godot 4 3D performance: measuring first (Profiler, Performance monitors), pipeline-compile hitches and shader baker, occlusion culling and visibility ranges, mesh LOD, MultiMesh, shadow/transparency costs, and a decision table for LightmapGI vs VoxelGI vs SDFGI vs SSIL vs ReflectionProbe. Read when frame time slips or before choosing global illumination.'
tags: [game-dev, godot, performance, rendering]
updated: 2026-12-03
---
# Godot 3D performance

Priority one is responsiveness: input feels instant, nothing slow on the main thread ([[responsiveness-and-latency]], [[perf-first-desktop]]). Docs version 4.7; per-feature version notes inline.

## Recommendations
- Budget in the project file (for example 16.6 ms per frame and under 400 MB) and **measure**; "feels fine" is not a measurement.
- Pool per-frame spawns; avoid `get_node()` in `_process`; few `SubViewport`s, sized once; no TAA on moving cards.
- Renderer is decided once and logged (Forward+ for desktop). Compatibility drops many features; check each below.

## How-to / examples
**1. Measure.**
- Debugger > **Profiler**: off by default; Start after the game runs. Columns: frame time, physics time, idle time; Inclusive vs Self. It does not support C# (docs). Click the graph at a spike, then enable script functions to see which ones cost.
- `Performance.get_monitor(Performance.TIME_PROCESS)`, `TIME_PHYSICS_PROCESS`, `RENDER_TOTAL_DRAW_CALLS_IN_FRAME`, `RENDER_TOTAL_OBJECTS_IN_FRAME`, `RENDER_TOTAL_PRIMITIVES_IN_FRAME`, `RENDER_VIDEO_MEM_USED`, `MEMORY_STATIC`, `OBJECT_ORPHAN_NODE_COUNT` (orphan nodes = leaks). Show them in an F3 overlay. `Performance.add_custom_monitor(&"game/hand_time_ms", callable)` adds your own (value must be zero or positive; slash sets the category).
- Manual timing: `Time.get_ticks_usec()` before and after a block.
- Viewport debug draw modes in the editor (Overdraw, Wireframe and others; menu path not re-checked) for GPU questions. 4.5-4.6 added tracing profiler support (Tracy, Perfetto, Instruments): needs a custom build/setup, not researched.
- CPU-bound vs GPU-bound: if `TIME_PROCESS`+physics is small but frame time is large, the GPU (or vsync) is the limit. Test by lowering `scaling_3d_scale`: if FPS rises a lot, you are GPU fill-bound ([[moody-3d-look-godot]] low-res render is a free win here).

**2. Stutter from pipeline compilation (docs `pipeline_compilations`).** Godot 4.4+ uses ubershaders: it precompiles at load and builds optimized variants in the background. Applies to **Forward+ and Mobile only**; Compatibility must show materials/particles on screen for at least one frame during loading. Limits: it only knows what the RenderingServer has seen; the **2D/canvas path has no precompilation** so UI/2D shaders hitch on first draw.
- Use the debugger's pipeline-compilation monitor (Canvas, Mesh, Surface, Draw, Specialization). A "Surface" spike mid-play means a feature was first enabled late; "Draw" should not happen (report it).
- Features not detected until used: MSAA level, reflection probes, SDFGI, VoxelGI, LightmapGI, shadow modes. Enable them in a small off-screen scene during loading; do not toggle them mid-game.
- Dynamically spawned effects (particles added by script): instance one hidden copy early.
- **Shader baker (4.5+)**: per export preset, Shader Baker > Enabled; bakes SPIR-V/DXIL/MIL into the PCK to cut first-launch load time (mainly D3D12 and Metal). It does not remove stutters (final pipelines depend on GPU/driver), is unsupported for web, headless exports and Compatibility, and `OS.has_feature("shader_baker")` is a built-in tag. 4.6 made Direct3D 12 the default for **new Windows projects**; existing projects keep Vulkan: lock the driver in the project file.

**3. Culling and LOD.**
- Frustum culling is automatic. **Occlusion culling** (docs): Project Settings > Rendering > Occlusion Culling > Use Occlusion Culling (Advanced toggle); add `OccluderInstance3D` to the level scene; **Bake Occluders**. Only opaque `MeshInstance3D` are baked (not MultiMesh, particles, CSG unless converted to a mesh in 4.4+; transparent surfaces excluded). Occludee AABB must be fully covered. Keep occludee Extra Cull Margin near 0. Moving an occluder (or a parent) at runtime rebuilds the BVH: hide/show it instead, or use a primitive occluder (`BoxOccluder3D`, `QuadOccluder3D`) for a door. Cost: CPU rasterization via Embree into a low-res buffer; raise Bake > Simplification or lower Occlusion Rays Per Thread if CPU suffers. Good for indoor scenes with many rooms; a single small casino room gains little: measure before baking.
- **Visibility ranges** (HLOD) on any `GeometryInstance3D`: `visibility_range_begin/end` and margins. Fade Mode Disabled is cheapest (hysteresis switch); Self/Dependencies force transparent rendering. Dither alternative: set margins 0 and use material Distance Fade = Object Dither.
- **Mesh LOD** is generated at import (4.6 improved preservation of multi-part meshes). Decals and lights have Distance Fade; use VisibleOnScreenEnabler3D/Notifier3D to pause far animations.
- `MultiMeshInstance3D` (docs `using_multimesh`): thousands of identical meshes in one draw call; set `transform_format` before `instance_count`; `visible_instance_count` limits what draws. **No per-instance culling** (all-or-nothing): split into several MultiMeshes by area. Docs: for thousands that need constant processing use the RenderingServer directly; MultiMesh pays off at hundreds of thousands. For chip stacks or card piles in one room, plain nodes are fine; MultiMesh is for crowds or foliage.
- **Automatic instancing**: MeshInstance3D sharing mesh+material draws instanced in Forward+ only; alpha-blended materials never auto-instance.

**4. Shadows, transparency, lights (docs).** One shadow-casting key light ([[moody-3d-look-godot]]); `shadow_enabled` has a significant cost; `distance_fade_shadow` on positional lights. Transparent objects sort back to front and cannot batch by material: keep few, move a small transparent area into its own surface. Many overlapping big transparent quads (smoke, fog cards) hurt fill rate. Static lights (bake mode Static) skip real-time lighting on baked meshes.

**5. Global illumination: choose once (docs `introduction_to_global_illumination`; fastest to slowest: ReflectionProbe, LightmapGI, VoxelGI, SSIL, SDFGI).**
| Technique | Renderers | Real-time | For a small moody interior |
|---|---|---|---|
| LightmapGI | all (baking needs RenderingDevice hardware) | baked | Best fit: cheap at runtime, up to 16 bounces, needs UV2 and re-import; dynamic objects get light via probes; no GI from dynamic lights; not usable for procedural levels |
| VoxelGI | Forward+ only | yes | Fully real-time, light leaks through thin walls, extents tuning; max 8 nodes visible at once; custom ShaderMaterial surfaces bake black |
| SDFGI | Forward+ only | semi | Zero setup, but costliest, leaks, cascade shifts, dynamic objects do not contribute; built for big open worlds |
| SSIL | Forward+ only | yes | Screen-space; no reflections; complement only |
| ReflectionProbe | all | optional | Reflections only; Once mode is cheap, Always is expensive |
LightmapGI workflow (docs `using_lightmap_gi`): Import dock > Meshes > Light Baking = Static Lightmaps; Lightmap Texel Size 0.2 default (use 0.5+ for big scenes); commit `*.unwrap_cache` files; mesh bake mode Static; LightmapGI node bakes only siblings/children; Environment Mode **Disabled** for interiors (avoids light leaks); `Dynamic` bake mode keeps direct light real-time and bakes only indirect; hidden lights still affect a bake (use bake mode Disabled); quality tiers Low to Ultra (iterate Low, final High); baking can use lots of VRAM (raise texel size if it crashes); save light data to external `.lmbake` so scenes stay small; Gen Probes subdiv default 8 for dynamic objects; max 8 LightmapGI nodes rendered at once. Static-baked surfaces get no real-time shadows from dynamic objects: use blob shadows/Decals, or keep the key light Dynamic and fills Static (docs' suggested hybrid). Baking cannot run in web editors. Denoiser: JNLM default (GPU compute); OIDN optional via Editor Settings path.

**6. Physics.** Jolt is the default 3D physics engine for **new** 3D projects since 4.6 (existing projects keep their setting); the standalone Godot Jolt extension (godot-jolt, MIT, last release v0.16.0-stable 2026-02-14) predates that and is not needed on 4.6+.

## Gotchas
- Depth prepass is on by default in Forward+ and Compatibility, but objects you cannot see still cost until culled (docs): add occluders or walls that create occlusion.
- Occlusion culling can wrongly cull if level geometry moved after the bake: re-bake or lower Simplification.
- Lightmaps break when UV2 is regenerated through the Mesh menu and the imported scene reloads (UV2 lost): use the import-time unwrap.
- Large worlds need origin shifting or large world coordinates; irrelevant for one casino floor.
- Profiling in the editor overstates cost: also profile an exported release build ([[godot-export-and-steam]]).
- `RENDER_VIDEO_MEM_USED` jumps after a lightmap or big texture load: budget it.

## Related
- [[moody-3d-look-godot]] — low-res render, fog, single light: the cheapest big wins
- [[godot-shaders-and-vfx]] — effects that trigger pipeline compiles
- [[blender-export-to-engines]] — mesh/UV2/LOD authoring before import
- [[responsiveness-and-latency]] — frame-time budgets and perceived speed
- [[gl-world-by-engine]] — world streaming and chunking per engine
- [[eng-measure-first-performance]] — the stack-independent measure-first method
- [[unity-performance]] — the Unity performance workflow

## Sources
- https://docs.godotengine.org/en/stable/tutorials/performance/optimizing_3d_performance.html, using_multimesh.html, pipeline_compilations.html (checked 2026-12-03)
- https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html, visibility_ranges.html, using_lightmap_gi.html, using_voxel_gi.html
- https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html
- https://docs.godotengine.org/en/stable/tutorials/scripting/debug/the_profiler.html, classes/class_performance.html
- https://godotengine.org/releases/4.5/ , /4.6/ ; https://godotengine.org/download/archive/
