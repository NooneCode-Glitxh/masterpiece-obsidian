---
description: 'Pixel tilesets and environments: tile sizes, seamless rules, 16-tile and 47-tile blob autotiling, Godot 4 TileSet terrain sets (match corners and sides), parallax layers, and keeping foreground and background readable. Read before drawing a tileset or building a level in Godot.'
tags: [pixel-and-2d-art, godot, tilemap]
updated: 2026-12-03
---
# Tiles and environments

## Recommendations
- One tile size per project ([[px-fundamentals]]). Draw the tileset in the project palette ([[px-palettes-and-color]]).
- Level tools: Tiled and LDtk are listed in [[toolbox-design-and-3d]]. Godot's built-in TileMapLayer is the default.

## How-to / examples
**Tile rules.**
- Tile edges must match their neighbours. Draw a 3x3 test patch while you work.
- Break repetition: 2 to 4 variants of the plain ground tile, placed at random. Do not rely on one tile with a conspicuous feature.
- Keep detail away from tile edges so tiles join smoothly; put cracks, pebbles and flowers in the middle.
- Saint11's environment tutorial titles: Tiles, Rock, Sand, Water, Wood, Metal, Vegetation, Clouds, Parallax, Modular [secondary, titles only].

**Autotile: how many tiles.**
| Method | Tiles | Handles |
|---|---|---|
| 4-bit (sides only) | 16 | Edges, no inner corners |
| 8-bit blob | 47 | Edges and inner corners |
| Dual-grid | 16 | Edges and corners, but tiles are drawn offset half a cell |
- Why 47 not 256: 8 neighbours give 256 masks. A corner only matters when both adjacent edges are filled; removing the rest leaves 47 [secondary, Red Blob Games and others].
- Generators exist for the 47 set: AutoBlob (an Aseprite extension that builds the set from 6 template tiles) and Blobsmith. I did not test either. Not checked.

**Godot 4 TileSet terrains** [src, Godot docs using_tilesets]:
1. Set tile size in the TileSet resource before creating the atlas. The atlas Texture Region Size normally matches.
2. Create a terrain set in the TileSet. Pick one mode: Match Corners and Sides (like the old 3x3 autotile, the 47-tile style), Match Corners (2x2), or Match Sides (3x3 minimal).
3. Add at least one terrain inside the set.
4. In Select mode, assign terrain set ID and terrain ID to each tile (-1 means none; set the terrain set to 0 or higher first).
5. Set each tile's peering bits to say which neighbours it matches (-1 = empty space).
6. Add Physics, Navigation or Occlusion layers on the TileSet, then draw polygons per tile (press F for a default rectangle).
- Paint with the Terrains tab in the TileMapLayer editor.

**Parallax.**
- 2 to 4 layers is enough. Far layers are lower contrast, cooler, less saturated, and smaller in detail; near layers have the strongest contrast.
- Move layers by whole pixels or accept small shimmer ([[px-fundamentals]] snap note). Godot's Parallax2D node does the scroll; its exact settings were not checked here.
- Saint11 has a Parallax tutorial [titles only].

**Foreground vs background separation.**
- Value: the playfield (where the player stands and collides) holds the highest contrast and brightest values. Background is darker or lower-contrast.
- Color: background in a narrower hue range, foreground and interactables accented.
- Detail: simple shapes behind the player, detail only on things that matter.
- Outline: outline foreground items and enemies; leave the background unoutlined.
- Light: a darkening overlay or fog behind the playfield is cheap and works.
- Same idea for 3D low-res scenes: [[moody-game-art]].

## Gotchas
- Seams (thin lines between tiles) in Godot: usually a filter or scale issue. Keep texture filter nearest and integer scale ([[px-tools-and-workflow]]).
- Painting 47-tile peering bits by hand is slow and error-prone; use a generator or the dual-grid method.
- A big level in one TileMapLayer with collisions on every tile can be heavy; merge or use bigger shapes. Not benchmarked here.

## Related
- [[px-fundamentals]] — tile size and scaling
- [[px-shading-lines-and-clusters]] — drawing tiles
- [[px-tools-and-workflow]] — Aseprite tilemap tricks and Godot import
- [[toolbox-design-and-3d]] — Tiled, LDtk, Pixelorama
- [[math-noise-and-procedural-generation]] — wave function collapse and noise levels
- [[math-geometry-collision-and-grids]] — grid math
- [[godot-shaders-and-vfx]] — 2D shader effects

## Sources
- https://docs.godotengine.org/en/stable/tutorials/2d/using_tilesets.html — tile size, terrain sets, peering bits, checked 2026-12-03
- https://www.redblobgames.com/articles/autotile/claude/ — 47-tile blob explainer (via search results, not opened), checked 2026-12-03
- https://community.aseprite.org/t/extension-autoblob-generate-the-full-47-tile-blob-autotile-set-from-6-template-tiles/28606 — AutoBlob (title only), checked 2026-12-03
- https://saint11.art/blog/pixel-art-tutorials/ — environment tutorial titles, checked 2026-12-03
