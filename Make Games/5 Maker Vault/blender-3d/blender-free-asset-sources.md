---
description: 'Where to get free 3D models, PBR textures, HDRIs and animation for game work (Poly Haven, ambientCG, Kenney, Quaternius, Poly Pizza, Sketchfab, Mixamo) with the license each one actually uses, attribution rules, and how to log credits. Read before importing or recommending any third-party asset, and note the hand-made-first default first.'
tags: [blender-3d]
updated: 2026-12-03
---
# Free 3D asset sources and licenses

License text below was read from each site's own page on 2026-12-03 unless marked "via search". Licenses change per pack or model, so the check happens again at download time.

## Recommendations
- **Default is hand-made.** A good default: do not import from Poly Haven, Sketchfab or Poly Pizza and do not use `generate_3d` unless that exact thing is requested; author models by hand or script. This note exists for when imports are requested, for approved placeholder/reference work, and for plan B of [[blender-clay-from-reference]] (shape could not be matched by hand; ask first).
- Never copy, decompile or lift assets from commercial games, even as references. Inspiration for layout and workflow only.
- When a source asset is used, retexture it to the game's look (tiny texture, nearest filter, shared palette) so it does not stand out; see [[blender-uv-baking-and-texturing]] and [[moody-game-art]].
- Record every third-party asset in the project's credits file the day it is added (below).

## How-to / examples
### The sources
| Source | What | License (primary source) | Attribution |
|---|---|---|---|
| Poly Haven (polyhaven.com) | HDRIs, PBR textures, 3D models | **CC0** for all assets: "any purpose, including commercial work"; can redistribute or sell inside a product | not required, appreciated |
| ambientCG (ambientcg.com) | PBR materials, HDRIs, some models | **CC0 1.0** ("You can include the raw files in your project, for example a video game") | not required; suggested line: "Created using <asset> from ambientCG.com, licensed under the Creative Commons CC0 1.0 Universal License." |
| Kenney (kenney.nl) | huge set of game kits, 2D and 3D, UI, audio | **CC0** (public domain), commercial OK | not required; "Kenney" mention welcome; do not use the Kenney logo separately |
| Quaternius (quaternius.com) | low-poly 3D kits, characters, animated packs | **each kit is either CC0 or the QAL License**; QAL differs only in that it **does not allow direct reselling**; license is in the kit's details panel and a `.txt` in the download | not required; modifying and combining packs is allowed; says no AI was used |
| Poly Pizza (poly.pizza) | low-poly models, includes archived Google Poly | **mixed per model**: CC0 and CC-BY (via search; the site page is script-rendered and was not readable); the Google Poly archive is CC-BY 3.0 | CC-BY needs credit: creator, title, link, license |
| Sketchfab | huge user library | **per model** Creative Commons or Standard/Editorial licenses; filter by "Downloadable" and license; NC (non-commercial) and ND (no derivatives) variants exist | per license; do not use NC in a commercial or monetized game |
| Mixamo (Adobe) | characters + animations | royalty-free use in games incl. commercial; **no redistribution of the raw files**; no credit needed (via search of Adobe's FAQ, 2022 thread, may be outdated) | none required |
| Blockbench / own art | Minecraft-style models | your own | n/a |

Fit for a PSX-style look: Kenney and Quaternius are clean low-poly with flat or atlas textures, so they retexture easily into the PSX style; Poly Haven models are high-detail PBR and will need a retopo and re-bake to sit beside 64 px props; ambientCG and Poly Haven textures work as **bake sources** (downscale and posterize), and Poly Haven HDRIs are for lighting reference in Blender, not for the moody Godot scenes ([[moody-3d-look-godot]] uses one hard light and near-black ambient).

### Check a pack in 60 seconds
1. Read the license file in the zip (Quaternius and Kenney include one) and the page's license badge.
2. CC0: use freely. CC-BY: log creator + link. NC or ND or "editorial": skip for shipped games.
3. Note the **source URL and date** in `CREDITS.md`.
4. Import into a scratch scene, check scale and triangle count ([[blender-bpy-scripting-cheatsheet]]), then retopo/bake if over budget.

### A credits log that holds up
```text
# CREDITS.md  (one line per third-party asset)
| Asset | Author | Source URL | License | Date added | Modified? |
| Palm tree | Poly by Google | https://poly.pizza/... | CC-BY 3.0 | 2026-12-03 | retextured |
| PavingStones036 | ambientCG | https://ambientcg.com/a/PavingStones036 | CC0 | 2026-12-03 | downscaled to 128 px |
```
For shipped mods, keep this log as the input for the credits and AI-disclosure text.

### Blender MCP imports
The Blender MCP exposes `search_assets` and `import_asset` (Poly Haven, Sketchfab, Poly Pizza). Imported models arrive at arbitrary scale: size them from the reported `world_bounding_box` and put them on the ground. Use them only when approved (see Recommendations).

## Gotchas
- "Free" is not "CC0". Poly Pizza and Sketchfab are the two where a model's own license decides; a bulk import without logging licenses is the common mistake.
- CC0 sites still have their own **terms of service for the website** (Poly Haven's ToS bars misuse of the site; the assets stay CC0).
- Quaternius QAL forbids reselling the kit itself, so never re-publish the raw pack inside your own asset pack.
- Mixamo likewise: shipping animations inside a built game is fine, selling or giving the raw files is not.
- Search summaries and third-party roundups were used for Poly Pizza, Sketchfab and Mixamo; confirm on the live page before shipping.
- AI-generated assets carry their own tool terms and, for some, no copyright; check before commercial use ([[real-art-routes]] has the generated-art licensing check).

## Related
- [[real-art-routes]] — Blender and Krita routes when art cannot be drawn in code, plus generated-art licensing
- [[design-art-resources]] — palette and art reference sites (Lospec and others)
- [[moody-game-art]] — how third-party art has to be reworked to fit the look
- [[blender-lowpoly-and-psx-modeling]] — budget and cleanup after importing
- [[blender-export-to-engines]] — exporting what you reworked

## Sources
- https://polyhaven.com/license (read 2026-12-03)
- https://docs.ambientcg.com/license/ (read 2026-12-03)
- https://kenney.nl/support (read 2026-12-03)
- https://quaternius.com/faq.html (read 2026-12-03)
- https://sketchfab.com/licenses (opened; only the standard vs editorial FAQ text was extracted, per-model terms not enumerated)
- https://gamefromscratch.com/poly-pizza-a-replacement-to-google-poly/ and https://support.google.com/poly/answer/7418679 (Poly Pizza mixed license, Google Poly CC-BY 3.0; via search, not opened)
- https://community.adobe.com/t5/mixamo-discussions/mixamo-faq-licensing-royalties-ownership-eula-and-tos/td-p/13234775 (Mixamo; via search summary)
