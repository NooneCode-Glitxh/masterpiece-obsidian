---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/BiomesReference/Examples/Components/minecraftBiomes_creature_spawn_probability.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Biome Documentation - minecraft:creature_spawn_probability

Probability that creatures will spawn within the biome when a chunk is generated.


## Biome Creature Spawn Probability Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| probability | *not set* | Decimal number | Probability between [0.0, 0.75] of creatures spawning within the biome on chunk generation. Value must be <= 0.75. | 