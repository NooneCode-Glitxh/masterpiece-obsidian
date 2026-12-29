---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/SpawnRulesReference/Examples/SpawnRulesComponents/spawn_brightnessfilter.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Spawn Rules Documentation - minecraft:spawn_brightnessfilter

Restricts mob spawning based on light level at the spawn location. Hostile mobs typically spawn in darkness (light level 0-7), while passive mobs spawn in brighter areas. Allows setting min/max brightness thresholds and whether to adjust for spawning on a block surface.


## Spawn BrightnessFilter Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| adjust_for_weather | false | Boolean true/false | When true, brightness is adjusted for the current weather (rain/thunder reduce light levels). | 
| max | 15 | Integer number | Maximum light level (0-15) at which this entity can spawn. Value must be <= 15. | 
| min | 0 | Integer number | Minimum light level (0-15) at which this entity can spawn. Value must be <= 15. | 