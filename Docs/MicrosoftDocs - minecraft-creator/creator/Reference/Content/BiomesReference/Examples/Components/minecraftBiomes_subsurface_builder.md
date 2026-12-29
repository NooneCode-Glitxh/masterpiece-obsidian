---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/BiomesReference/Examples/Components/minecraftBiomes_subsurface_builder.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Biome Documentation - minecraft:subsurface_builder

Sub Surface Builders allow specifying a `minecraft:surface_builder` to be applied to biomes located underneath regular terrain surface. Note, however, that pre-existing surface builder types' processing have not been updated to accommodate the ability to specify them for sub-terrain height ranges, which may lead to unexpected results when using them.

> [!Note]
> This item requires a format version of at least 1.26.30.


## Subsurface Builder Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| builder | *not set* | Object | Controls block types and strategy used for terrain generation. | 