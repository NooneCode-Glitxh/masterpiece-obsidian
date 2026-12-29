---
description: 'Pixel art color: how many colors, building ramps with hue shifting (Slynyrd method), named Lospec palettes with color counts and authors, contrast for readability, and when to dither. Read before picking a palette for a sprite, tileset or Minecraft texture.'
tags: [pixel-and-2d-art, color, game-dev]
updated: 2026-12-03
---
# Pixel art palettes and color

## Recommendations
- Dark low-res games often use a fixed palette quantized from Lospec ([[moody-game-art]]). General color science (OKLCH, contrast numbers) lives in [[color-and-type]] and [[color-perception-and-contrast]]; do not repeat it here.
- One palette per game. Every sprite, tile, UI piece and icon uses it.

## How-to / examples
**How many colors.** Fewer than you think. A character often needs 8 to 16 colors, a whole game 16 to 64 [est, common practice]. The named palettes below range from 16 to 64.

**Ramps.** A ramp is a set of colors going dark to light that belong together. Slynyrd's Pixelblog 1 [community, well known]:
- Brightness rises steadily along the ramp, with smaller steps near white.
- Saturation peaks in the middle and drops at both ends. High saturation plus high brightness looks garish.
- Hue shifts along the ramp. He shifts toward warmer as colors get lighter, 20 degrees per swatch as a near-maximum. Ramps with no hue shift look flat.
- Start from one vibrant mid color; pick its hue freely. His big "Mondo" palette is 128 colors: 8 ramps of 9, plus neutrals. You do not need that size.
- Aim for even contrast between neighbours. "Trust your eyes over formulas."
- Common rule of thumb [est]: shadows drift cooler (blue/purple), lights warmer (yellow). Reverse it for a moody cold-light scene.

**Lospec palettes worth knowing** (names, counts and authors read from each Lospec page 2026-12-03):
| Palette | Colors | Author | Feel |
|---|---|---|---|
| PICO-8 | 16 | credited to Lexaloffle's console | Hard, saturated; also fits TIC-80 |
| Sweetie 16 | 16 | GrafxKid | Soft, vibrant; TIC-80 default per commenters |
| Endesga 32 | 32 | ENDESGA | General purpose; preset in Aseprite and others per commenters |
| Apollo | 46 | AdamCYounis | Balanced, 16-bit feel |
| Resurrect 64 | 64 | Kerrie Lake | Muted, cozy; ramps sit side by side, so it is easy to use |
- DB32 (DawnBringer) was not fetched (URL 404 from my guess). Search Lospec by name. Not checked.
- On Lospec you can filter by exact/min/max color count and download PNG, PAL, ASE, GPL, HEX ([[design-art-resources]]).

**Readability contrast.**
- Check value first: convert the scene to greyscale. Player, enemies, pickups and hazards must separate from the floor in greyscale.
- Pixel art usually needs higher contrast than painting, because few shades exist. One Minecraft-texture guide suggests a 110 to 140 percent contrast boost [community, one source].
- Reserve the brightest and most saturated colors for things the player must notice.
- Colorblind-safe: do not rely on red vs green alone; add shape or value difference.

**Dithering: when and how.**
- Use it to blend between two palette colors where you lack a middle shade: gradients on big areas, sky, fog, a PSX/moody look ([[moody-game-art]]).
- Ordered (Bayer-style) patterns look clean and match old hardware. Noise/random dithering looks messy on sprites.
- Avoid on small sprites and faces. Avoid on moving characters over a dithered background; it vibrates.
- Minecraft vanilla textures avoid checkerboard dithering as a style choice [community]. Do the same for packs that must match vanilla.
- Keep a dither strictly to 2 colors per area, from adjacent ramp steps.

## Gotchas
- Adding "just one more color" per sprite is how a palette dies. Add colors to the palette only after trying the existing ones.
- Pure black outlines plus pure white highlights flatten the mood. Use your darkest and lightest ramp colors.
- A palette that looks good in the editor can look different after Godot's CanvasModulate/Light2D. See [[godot-lessons]] (exact palette colors need their own light layer).

## Related
- [[px-shading-lines-and-clusters]] — how to place the ramp colors
- [[px-fundamentals]] — resolution first
- [[color-and-type]] — OKLCH and contrast thresholds
- [[color-perception-and-contrast]] — how color is actually seen
- [[moody-game-art]] — dithered dark look
- [[design-art-resources]] — more palette tools
- [[aic-image-and-texture]] — palette-reducing generated art

## Sources
- https://www.slynyrd.com/blog/2018/1/10/pixelblog-1-color-palettes — ramps, hue shift, Mondo, checked 2026-12-03
- https://lospec.com/palette-list/pico-8 , /resurrect-64 , /apollo , /endesga-32 , /sweetie-16 — counts, authors, checked 2026-12-03
- https://www.planetminecraft.com/blog/useful-tips-when-making-a-texture-pack/?p=2 — via search summary, contrast/noise views, checked 2026-12-03
