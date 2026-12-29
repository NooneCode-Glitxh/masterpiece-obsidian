---
description: 'A default way to make a 3D model from a reference in Blender through the Blender MCP: set up the reference, mold the shape in plain grey clay until it matches, color it only after, and fall back to a generated or library model only when the shape cannot be matched. Read before modeling anything from a picture, a real object or a TikTok-style showcase render.'
tags: [blender-3d, workflow, reference, clay-render]
updated: 2026-12-03
---
# Clay from reference

## Recommendations
- **Shape first, in clay.** Take a reference, then mold the clay out of it to match, coloring after. No color, texture or material work until the grey shape matches the reference.
- **Fallback, not default:** "if you can't get the shape right, then we can use the 3D modeling". A generated model (MCP `generate_3d` from the reference image) or a library model is the plan B. Hand-molded stays plan A.
- `generate_3d` may cost a credit: that is spending money, so ask before each use. A free library model (Sketchfab, Poly Pizza) needs its license checked, see [[blender-free-asset-sources]].
- Showcase renders can stay as clay renders: one matte grey material, soft light. That look reads clean because there are no textures to get wrong.

## How-to / examples
1. **Reference in.** Ask for the reference (image, several angles if available) or find one. For objects with known views (cars, props) load side, front and top views as image empties on their axes. For a single photo, match the camera to the photo so renders line up (fSpy is the usual free tool for this [community]).
2. **Clay material.** One Principled BSDF: light grey base color, high roughness, no texture. Same material on every part while shaping.
3. **Mold in passes,** rendering from the reference's camera after each one and placing render and reference side by side (`look`, small `max_size`):
   - block the big volumes and the silhouette;
   - secondary forms (panels, wheel arches, limbs, openings);
   - details (bevels, seams, small parts).
   Fix the biggest silhouette or proportion mismatch before the next pass. Methods: box modeling for hard surface, sculpt (Dyntopo/Multires) for organic, often both.
4. **Shape gate.** Show the clay next to the reference. Move on only when the shape matches.
5. **Color after.** Then materials and color per part (physical values, no flat single-color surfaces unless the clay look is the goal).
6. **Plan B** when the shape still does not match after real passes: ask first, then `generate_3d` from the reference image or import a licensed library model, size it from `world_bounding_box`, and keep going from step 3 (clean it up and re-mold the parts that are off). Color still comes last.

## Gotchas
- Judging shape with color on hides mistakes: keep everything grey until the shape gate.
- A render from a different angle than the reference makes good shapes look wrong and wrong shapes look fine. Always match the camera first.
- Generated and imported models arrive at arbitrary scale and with messy topology; game assets still need the project budget ([[blender-lowpoly-and-psx-modeling]]).

## Defaults
- Clay-from-reference is the default route for reference-based models; generation or import is the fallback when the shape cannot be matched, with approval for anything that costs credits.

## Related
- [[blender-free-asset-sources]] — licenses for the plan B library route
- [[blender-bpy-scripting-cheatsheet]] — MCP traps and scripting rules
- [[blender-lowpoly-and-psx-modeling]] — budgets when the model is a game asset
- [[blender-uv-baking-and-texturing]] — the color step for game assets
- [[aic-3d-and-animation]] — what the AI 3D generators are and cost

## Sources
