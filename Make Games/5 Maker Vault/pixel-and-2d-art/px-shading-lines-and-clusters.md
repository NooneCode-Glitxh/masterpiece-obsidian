---
description: 'Pixel art drawing technique: light source, pillow shading, banding, jaggies, hand anti-aliasing, outlines and selective outlining, clusters. Read before drawing or critiquing any sprite, tile or texture, or when a sprite looks flat or noisy.'
tags: [pixel-and-2d-art, technique]
updated: 2026-12-03
---
# Shading, lines and clusters

## Recommendations
- Judge by looking. Draw it, view it at 1x in the real game, then fix. See [[px-fundamentals]] for resolution.
- Match one style across a project (outline or no outline, AA or no AA). Pick once.

## How-to / examples
**Light source.** Pick one direction (top-left is the common default [est]) and write it in the project notes. Every sprite and tile uses it. Cast shadows and form shadows follow it.
- Three tones are enough for a flat object: light, base, shadow. Add a fourth (deep shadow or bounce light) only on big shapes.
- Light the big forms first (head, torso, legs), then add detail.

**Clusters.** A cluster is a group of same-colored pixels that reads as one shape.
- Draw with clusters, not single stray pixels. Stray single pixels ("orphans", noise) read as dirt.
- Keep cluster edges clean. Each cluster has a clear job: a highlight, a fold, a shadow.
- Fewer, larger clusters read better when the sprite moves.

**Pillow shading (avoid).** Shading that follows the outline with the light in the middle and dark around the rim, ignoring the light source. TU Delft's Pixel Fixer paper cites Michael Azzi's Pixel Logic for the definition: concentric strips that trace the outline [secondary].
- Fix: place the light on one side, put the shadow on the opposite side, and let the outline's own curve not dictate shading.
- Think of the object in 3D before placing pixels [secondary, Adobe guide].

**Banding (avoid).** Neighbouring color segments with aligned ends, making stripes (same paper cites Azzi) [secondary].
- Fix: stagger the ends of adjacent shade bands, or merge bands, or use a few clean clusters.

**Jaggies and hand anti-aliasing.**
- Jaggies are the staircase look on lines and curves, strongest at low resolution [community, Pixel Grimoire].
- A clean line goes in steady runs: 1-1-1, 2-2-2, or an even step like 1-2-1-2. Uneven runs (1-3-1-2) look broken.
- Hand AA: put an in-between color on the step corners of a curve. Only use it at 1x, only with ramp colors, and not on a sprite that will be rotated or sit on a changing background (the AA halo shows). Parmesan has a primer [secondary, not read in full].
- Many styles skip AA on outer edges and keep it internal. Minecraft vanilla textures avoid AA [community].

**Outlines.**
- Solid dark outline: easiest to read on busy backgrounds. Good for characters and pickups.
- Colored outline (darker shade of the fill, not black): softer, more modern.
- Selective outlining ("sel-out"): outline color lightens where the sprite is lit and darkens in shadow; internal lines use the color of the part closer to the viewer [secondary, Lospec article]. It suits some styles and not others, so test it.
- No outline: needs strong value contrast with the background.
- Aseprite has an outline feature; Saint11 has a quick tutorial on it [secondary].

**Texture and materials.** Show material with the shape of the highlight, not more colors: metal = hard bright line and high contrast; cloth = soft broad folds; stone = chunky clusters with a few cracks; water = horizontal streaks.

**Quick fix checklist when a sprite looks bad:**
1. Fill it with one color. Is the silhouette clear?
2. Is there a single light direction?
3. Any orphan pixels or banding?
4. Convert to greyscale. Do the values separate?
5. View at 1x and 2x on the real background.

## Gotchas
- More colors do not fix bad shape. Fix the silhouette first.
- Over-detail: a 16x16 sprite with 6 colors and 12 clusters turns to mush.
- Copying a reference pixel for pixel is fine for study, not for shipping ([[free-game-assets]] for assets you can ship).

## Related
- [[px-fundamentals]] — silhouette and resolution
- [[px-palettes-and-color]] — ramps and dithering
- [[px-tiles-and-environments]] — tile edges and seams
- [[px-tools-and-workflow]] — Aseprite outline tool and other editors
- [[moody-game-art]] — dark dithered style
- [[style-catalog]] — where pixel art sits among visual styles

## Sources
- https://repository.tudelft.nl/file/File_65d43acd-9779-4eab-999b-9bcd4f0a96a9 — banding and pillow shading definitions citing Azzi, via search summary, checked 2026-12-03
- https://lospec.com/articles/pixel-art-outlines-part-2-using-color — selective outlining, via search summary, checked 2026-12-03
- https://lospec.com/pixel-art-tutorials — tutorial list (Pixel Logic by Michael Azzi, Shading by Pedro Medeiros), checked 2026-12-03
- https://pixelparmesan.com/anti-aliasing-fundamentals-for-pixel-artists — AA primer, title only, checked 2026-12-03
