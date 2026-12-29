---
description: 'Index of the Blender 3D category: sourced know-how for making game-ready assets in Blender 5.x for Godot, Unity, Roblox and Minecraft: modeling budgets, UV and baking, rigging, export settings, scripting, free asset sources. Pick notes by their one-line description.'
tags: [blender-3d, index]
updated: 2026-12-03
---
# Blender 3D

| Note | What's in it |
|---|---|
| [[blender-lowpoly-and-psx-modeling]] | What to count (vertices vs triangles), sourced budget anchors (Roblox 20k, Polycount range), topology for deformation, triangulating, shading in Blender 4.1+/5.x, PSX facts and the Blender side of the look (vertex-color AO bake), and why a multi-million-triangle render master is not a game mesh. Read before modeling anything for a game. |
| [[blender-uv-baking-and-texturing]] | Texel density, unwrap and pack, a verified high-to-low normal bake script, what the glTF exporter reads from a material (roughness G / metallic B), pixel textures with Closest interpolation, backface culling. Read before unwrapping, baking or texturing. |
| [[blender-rigging-and-animation-export]] | Rigify from a script (and its 160 deform bones), automatic weights, bone-influence limits per engine, NLA tracks to named glTF clips, Godot loop and root-motion hints, Mixamo route and license, the 5.x action API change. Read before rigging or animating. |
| [[blender-export-to-engines]] | glTF for Godot 4 with the -col/-vcol/loop import hints, FBX axis and scale for Unity, Roblox FBX rules and limits, Minecraft Java via Blockbench with limits by version. Read before exporting, or when a model arrives wrong. |
| [[blender-bpy-scripting-cheatsheet]] | Headless `blender -b -P`, data API over ops, temp_override batch apply, node lookup by type, stats, the Blender MCP traps, and what broke in Blender 5.0. Read before writing any Blender script. |
| [[blender-clay-from-reference]] | A default for modeling from a reference: match the camera, mold the shape in grey clay until it matches side by side, color after, and a generated or library model only as plan B. Read before modeling anything from a picture. |
| [[blender-free-asset-sources]] | Poly Haven, ambientCG, Kenney, Quaternius, Poly Pizza, Sketchfab, Mixamo: what each license really allows, attribution, a credits log, and a hand-made-first default. Read before using any third-party asset. |
