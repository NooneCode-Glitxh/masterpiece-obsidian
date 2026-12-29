---
description: 'Vector and hand-drawn 2D game art that is not pixel art: tool choices (Krita, Inkscape), shape language, consistent line weight, and 2D rigging with Godot Skeleton2D/Bone2D, Spine (prices) and DragonBones (not checked). Read before making smooth-art characters, props or animation for a 2D game.'
tags: [pixel-and-2d-art, 2d, godot, animation]
updated: 2026-12-03
---
# 2D art that is not pixel art

## Recommendations
- Real, complex design art beats simple code-drawn shapes for logos and brand art. For game art the same holds: use a real tool or generator, not hand-typed SVG circles. Routes: [[real-art-routes]].
- Each game gets its own look. Write the style in the project CLAUDE.md before drawing ([[style-catalog]]).

## How-to / examples
**Tool choice.**
| Job | Tool | Why |
|---|---|---|
| Hand-drawn / painted characters, backgrounds | Krita (free) | Brushes, 2D animation, wrap-around mode for seamless textures [src via [[real-art-routes]]] |
| Clean vector props, UI, logos | Inkscape (get it from the official site; the GitHub repo is a mirror) [[toolbox-design-and-3d]] | Scales to any size, export PNG at the game's size |
| Layout + vector + pixel in one | Affinity (free for individuals per [[real-art-routes]]) | One file for sheet and export |
| Icons | See [[icon-systems]] | Grid and stroke rules |
| Generated concepts | See [[aic-image-and-texture]] | Use as reference; redraw or clean before shipping |
- Export from vector at the final in-game size, or 2x for crisp downscale. Do not let the engine scale a big PNG down for tiny sprites without mipmaps on; set filter linear for smooth art (opposite of pixel art, see [[px-tools-and-workflow]]).

**Shape language** (common design practice [est]).
- Circles feel friendly and safe; squares feel stable and solid; triangles feel dangerous and fast. Give heroes, bosses and neutral NPCs different base shapes.
- Use big, medium, small shape hierarchy in every character. Silhouette test is the same as pixel art ([[px-fundamentals]]).
- Keep one proportion system (head-to-body ratio) for the cast.

**Consistent line weight.**
- Pick an outline weight in pixels at final game size (for example 2 px at 1080p) and scale by the asset's size on screen, not by the canvas size you drew it on.
- Heavier line on outer silhouette, lighter on inner detail, if you use varying weight at all. Keep the rule the same across every asset.
- Export checks: put a sheet of all assets side by side; mismatched line weight shows immediately.
- Colors: one palette per game ([[color-and-type]]); flat fills with 1 or 2 shade steps keep a vector look cohesive.

**2D rigging options.**
- **Godot Skeleton2D / Bone2D** (built in, free) [src, Godot docs]: build a Polygon2D for each body part, add a Skeleton2D node under the root with Bone2D children, assign the Skeleton property on each polygon, set the rest pose (redo it whenever bones are added or removed), then use "Sync Bones to Polygon" once. Bent polygons can look wrong because Godot makes internal triangles; add internal vertices to fix it. The docs recommend the cutout animation tutorial first, and the page is marked "work in progress" in several versions, so check the stable page. Exact current menu labels not verified.
- **Cutout animation** without bones: separate sprites per part, animate with AnimationPlayer. Simplest, lowest cost.
- **Spine** (paid, Esoteric Software): Essential $69 and Professional $379 on the purchase page when checked, each per named user; meshes need Professional [src, esotericsoftware.com/spine-purchase]. A free trial exists but saving and exporting need a license. Price is a conflict with the $0-spend goal; only buy for a project that pays.
- **DragonBones**: free 2D skeletal tool; its current status, license and Godot support were not checked.
- Frame-by-frame in Krita or Aseprite: more work, full control, works for any engine.
- Pick by how many characters. A few hero characters: bones or cutout. Many tiny ones: frame-by-frame or pixel art.

**Animation feel.** Squash and stretch, anticipation, a 2 to 3 frame hold on impact. See [[game-feel]] and [[toolbox-game-feel-and-juice]].

## Gotchas
- Mixing flat vector props with painted backgrounds looks off. Pick the render level and match it.
- Large uncompressed PNG sheets cost VRAM; trim and pack ([[godot-3d-performance]] is 3D, check 2D memory yourself).
- A rig with polygon deformation is hard to debug. Keep joints at the part overlaps.
- Spine runtime licensing for engine use is separate in practice; not checked.

## Related
- [[px-fundamentals]] — silhouette and scale discipline
- [[px-tools-and-workflow]] — export and Godot import
- [[real-art-routes]] — art tool routes
- [[icon-systems]] — icon rules
- [[free-game-assets]] — Kenney and other free 2D packs
- [[godot-shaders-and-vfx]] — outlines and effects in shaders

## Sources
- https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html — Skeleton2D/Bone2D flow (via search summary; direct fetch of another URL was 404), checked 2026-12-03
- https://esotericsoftware.com/spine-purchase — Spine prices and trial, checked 2026-12-03
