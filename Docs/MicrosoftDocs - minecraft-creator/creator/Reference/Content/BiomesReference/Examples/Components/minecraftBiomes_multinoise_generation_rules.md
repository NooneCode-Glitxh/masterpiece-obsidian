---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/BiomesReference/Examples/Components/minecraftBiomes_multinoise_generation_rules.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Biome Documentation - minecraft:multinoise_generation_rules

Controls how this biome is instantiated (and then potentially modified) during world generation of the nether.

> [!Note]
> This is a pre-Caves and Cliffs component and is unused for custom biomes.


## Biome Multinoise Generation Rules Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| target_altitude | *not set* | Decimal number | Altitude with which this biome should be generated, relative to other biomes. | 
| target_humidity | *not set* | Decimal number | Humidity with which this biome should be generated, relative to other biomes. | 
| target_temperature | *not set* | Decimal number | Temperature with which this biome should be generated, relative to other biomes. | 
| target_weirdness | *not set* | Decimal number | Weirdness with which this biome should be generated, relative to other biomes. | 
| weight | *not set* | Decimal number | Weight with which this biome should be generated, relative to other biomes. | 