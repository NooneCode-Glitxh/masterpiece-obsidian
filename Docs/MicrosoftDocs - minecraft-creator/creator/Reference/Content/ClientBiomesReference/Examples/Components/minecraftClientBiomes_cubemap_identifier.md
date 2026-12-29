---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ClientBiomesReference/Examples/Components/minecraftClientBiomes_cubemap_identifier.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Client Biome Documentation - minecraft:cubemap_identifier

Set the identifier used for cubemap in Vibrant Visuals mode. Identifiers must resolve to identifiers in valid Cubemap JSON schemas under the "cubemaps" directory. Biomes without this component will have default cubemap settings.

> [!Note]
> Added in 1.21.130 to apply a custom cubemap (defined in the resource pack's `cubemaps/` directory) for Vibrant Visuals skybox lighting on a client biome.

> [!Note]
> This item requires a format version of at least 1.21.130.


## Client Biome Cubemap Identifier Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| cubemap_identifier | *not set* | String | Identifier of cubemap definition to use | 