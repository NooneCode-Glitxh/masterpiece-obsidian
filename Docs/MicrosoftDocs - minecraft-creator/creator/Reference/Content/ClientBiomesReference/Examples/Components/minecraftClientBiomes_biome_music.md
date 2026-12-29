---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ClientBiomesReference/Examples/Components/minecraftClientBiomes_biome_music.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Client Biome Documentation - minecraft:biome_music

Affects how music plays within the biome.

> [!Note]
> This item requires a format version of at least 1.21.50.


## Minecraft Biome Music Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| music_definition | *not set* | String | Music to be played when inside this biome. If left off or not found the default music will be determined by the dimension. Empty string will result in no music. | 
| volume_multiplier | *not set* | Decimal number | Multiplier gradually applied to music volume when the audio listener is inside this biome. Must be between 0 and 1, inclusive. This item requires a format version of at least 1.21.50. | 