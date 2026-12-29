---
description: 'Pixel art basics for a solo game dev: how to pick a resolution and canvas size, integer scaling in Godot (and what is not checked for Unity), mixels, silhouette-first sprites and readability at small sizes. Read before starting any pixel-art game, sprite or icon.'
tags: [pixel-and-2d-art, game-dev, godot]
updated: 2026-12-03
---
# Pixel art fundamentals

## Recommendations
- For a dark, low-res, dithered look see [[moody-game-art]]; that is a low-res 3D look, not a flat pixel-sprite game. This note is for true 2D pixel work.
- Decide the resolution once, at the start, and write it in the project CLAUDE.md. Changing it later means redrawing everything.

## How-to / examples
**Pick the resolution first.** The game's base viewport sets the pixel size of everything.
- Godot docs [src]: most pixel-art games use viewports between 256x224 and 640x480. 640x360 is "a good baseline" because it scales cleanly by whole numbers to 1280x720, 1920x1080, 2560x1440 and 3840x2160.
- Smaller base = chunkier pixels, faster to draw, harder to show faces and text. Larger base = more detail, more work per frame.

**Canvas sizes by genre** (common practice [est]; not an official rule, tune to the base viewport):
| Genre | Tile | Character | Notes |
|---|---|---|---|
| Platformer | 16x16 | 16x24 to 32x32 | 640x360 view shows 40x22.5 tiles |
| Top-down RPG | 16x16 or 32x32 | 16x24 or 32x32 | Keep one tile size for the whole project |
| Card/casino/UI heavy | any | n/a | Icons 16x16 or 32x32; text needs its own pixel font |
| Minecraft textures | 16x16 | n/a | See [[px-tools-and-workflow]] |
- Draw sprites on a canvas that is a multiple of the tile (character 1 tile wide and 1.5 or 2 tall). Leave a 1 px empty border if you outline.

**Integer scaling in Godot 4** [src, Godot docs multiple_resolutions]:
- Base window size = your viewport size (e.g. 640x360).
- Stretch Mode `viewport`. Use `canvas_items` only if sprites need sub-pixel movement or you want a high-res 3D viewport.
- Stretch Aspect `keep` (black bars) or `expand` (more aspect ratios; anchor Controls).
- Stretch Scale Mode `integer`. Example in the docs: 640x360 in a 1366x768 window shows at 2x (1280x720) with black bars.
- Use Exclusive Fullscreen, not plain Fullscreen. The 1 px reduction in plain Fullscreen can make integer scaling pick a smaller factor.
- Table of the same settings for UI: [[godot-ui-and-themes]]. Import filter settings: [[px-tools-and-workflow]].
- Unity: the 2D Pixel Perfect Camera package exists, but I did not check its current settings in 6. Not checked.

**Mixels (avoid).** A mixel is a pixel of a different size mixed into one image: a rotated sprite, a scaled sprite, a UI element at 2x on a 1x scene, text at a different pixel size.
- Rotation of a sprite in engine creates mixels. Draw rotated frames, or rotate only tiny/fast things (particles).
- Scale sprites only by whole numbers, and only if the whole scene scales with them.
- Sub-pixel camera movement shimmers. Snap positions to whole pixels (Godot project setting "Snap 2D Transforms to Pixel"; the importing docs page did not cover it, check Project Settings).

**Silhouette first.** Fill the shape in one flat color. If you cannot tell what it is, shading will not save it. Saint11's tutorial list has a Silhouette lesson [secondary, titles only].
- Give each character a distinct shape: a hat, a tail, a wide stance. Not just a different color.
- Test at 1x on the real screen, and at half size (squint). If two enemies look alike at 1x, change the shape.

**Readability at small sizes.**
- Hero and enemies: strong value contrast against the ground. Mid-grey enemies on a mid-grey floor vanish.
- 1 px details disappear when the sprite moves. Make eyes, weapons and hit-flash 2 px or bigger.
- Icons: 16x16 holds one idea. Use the same outline rule on all of them ([[icon-systems]] for non-pixel icon rules).
- Text: use a pixel font drawn for your size, never a scaled vector font ([[lt-choosing-fonts]] lists pixel fonts).

## Gotchas
- Mixing 16 px and 32 px tiles in one scene looks like a bug unless it is a deliberate style.
- AI-generated "pixel art" is not on a real pixel grid. Pixel counts drift and anti-aliasing leaks in. Downscale to the true grid and palette-reduce ([[aic-image-and-texture]]).
- A window size that is not a multiple of the base size gives black bars, not blur, only if scale mode is `integer`.

## Related
- [[px-palettes-and-color]] — colors for these sizes
- [[px-shading-lines-and-clusters]] — drawing technique
- [[px-tiles-and-environments]] — tilesets at the chosen tile size
- [[px-tools-and-workflow]] — editors and engine import
- [[moody-game-art]] — dark low-res look
- [[godot-ui-and-themes]] — stretch settings table
- [[game-feel]] — snap and shimmer feel

## Sources
- https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html — viewport sizes, stretch mode, integer scale, exclusive fullscreen, checked 2026-12-03
- https://saint11.art/blog/pixel-art-tutorials/ — tutorial titles only (page has no written advice), checked 2026-12-03
