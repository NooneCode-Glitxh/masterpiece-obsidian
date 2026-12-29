---
type: guide
from: "Facepunch/sbox-docs"
source: "https://github.com/Facepunch/sbox-docs/blob/HEAD/docs/rendering/effects/decals/decaldefinition.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# DecalDefinition

A DecalDefinition holds what a single Decal should look like. It describes its color, normals, roughness, metalness and ambient occlusion. If you define a Height texture, it will define its parallax too.


![](./images/decaldefinition.png)



| Parameter | Meaning |
|-----------|---------|
| Tint      | Tint the color of the decal. |
| Color Mix | If 1 the Color texture will be full alpha, if 0 it will be invisible. Useful if you just want normals. |
| Width, Height | The size the decal should appear in the world by default. |
