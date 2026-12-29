---
description: 'GitHub repos for 2D art, pixel art, 3D asset handling and level design: Blender glTF exporter, glTF-Transform, meshoptimizer, Draco, Pixelorama, LibreSprite, Penpot, Tiled, LDtk, Khronos sample assets, with license and freshness. Read when processing art or models for a game or site.'
tags: [toolbox, design, blender, 3d, art]
updated: 2026-12-03
---
# Toolbox: design, art and 3D

Stars and last push from the GitHub API on 2026-12-03. For art sources (not code) see the Blender free-asset note.

## How-to / examples

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [KhronosGroup/glTF-Blender-IO](https://github.com/KhronosGroup/glTF-Blender-IO) | The Blender glTF importer/exporter; issues list known export bugs | Apache-2.0 | 1695 / 2026-11-26 | Export problems to Godot, Unity or three.js |
| [donmccurdy/glTF-Transform](https://github.com/donmccurdy/glTF-Transform) | CLI and JS to optimize, prune, resize textures, compress glTF | MIT | 2116 / 2026-11-30 | Shrinking models before shipping |
| [zeux/meshoptimizer](https://github.com/zeux/meshoptimizer) | Mesh simplify, LOD, compression | MIT | 9064 / 2026-12-02 | Auto LODs and smaller web models |
| [google/draco](https://github.com/google/draco) | Mesh compression | Apache-2.0 | 7577 / 2026-12-02 | Web delivery of large meshes |
| [KhronosGroup/glTF-Validator](https://github.com/KhronosGroup/glTF-Validator) | Checks a glTF file is valid | Apache-2.0 | 486 / 2026-11-24 | A model loads in one engine but not another |
| [KhronosGroup/glTF-Sample-Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) | Test models for PBR and features | per-asset licenses | 1189 / 2026-11-29 | Testing a shader or loader |
| [Orama-Interactive/Pixelorama](https://github.com/Orama-Interactive/Pixelorama) | Free pixel-art editor | MIT | 11287 / 2026-11-30 | Sprites, tiles, animation |
| [LibreSprite/LibreSprite](https://github.com/LibreSprite/LibreSprite) | Free fork of the old Aseprite | GPL-2.0 | 8918 / 2026-11-21 | Familiar Aseprite-style workflow, free |
| [penpot/penpot](https://github.com/penpot/penpot) | Open-source design tool (Figma-like, can self-host) | MPL-2.0 | 63118 / 2026-12-03 | UI mockups without a Figma seat |
| [mapeditor/tiled](https://github.com/mapeditor/tiled) | Tile map editor | custom (GPL/BSD mix, not checked) | 13112 / 2026-11-23 | 2D levels for Godot or Unity |
| [deepnight/ldtk](https://github.com/deepnight/ldtk) | Level editor with auto-tiling rules | MIT | 5055 / 2026-11-24 | Top-down or platformer levels |
| [KenneyNL/Starter-Kit-3D-Platformer](https://github.com/KenneyNL/Starter-Kit-3D-Platformer) | Small Godot 3D platformer starter | MIT | 1290 / 2026-03-12 | A clean small Godot example to read |
| [BlenderKit](https://github.com/BlenderKit/Blendkit) | Asset browser add-on source | GPL-2.0 | 299 / 2026-12-03 | Check each asset license in the add-on |

Skip: `inkscape/inkscape` on GitHub is a mirror (last push 2022); get it from the official site. `aseprite/aseprite` is source-available, not free for binaries.

## Gotchas
- Always check each downloaded asset's own license (CC0, CC-BY, no-resale) before use in a game you sell.
- Run glTF-Transform on a copy; compression can break skinned meshes or vertex colors the PSX look depends on.
- Draco and meshopt compressed files need loader support in the engine; Godot import does not read all of them.
- Tiled and LDtk exports are JSON; version them with the project.

## Related
- [[blender-export-to-engines]] — exporter settings for Godot and Unity
- [[blender-free-asset-sources]] — where to get assets
- [[blender-lowpoly-and-psx-modeling]] — the look
- [[blender-uv-baking-and-texturing]] — texture prep
- [[real-art-routes]] — art options
- [[icon-systems]] — icon sets
- [[client-work-ip-and-stock-licenses]] — license limits
- [[blender-bpy-scripting-cheatsheet]] — scripting Blender

## Sources
- https://github.com/KhronosGroup/glTF-Blender-IO
- https://github.com/donmccurdy/glTF-Transform
- https://github.com/zeux/meshoptimizer
- GitHub API per repo, read 2026-12-03
