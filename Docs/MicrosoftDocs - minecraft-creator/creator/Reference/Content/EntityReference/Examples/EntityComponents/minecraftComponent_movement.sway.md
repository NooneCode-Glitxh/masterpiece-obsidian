---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_movement.sway.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:movement.sway

This move control causes the mob to sway side to side giving the impression it is swimming.


## Entity Sway Movement Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| max_turn | 30 | Decimal number | The maximum number in degrees the mob can turn per tick. | 
| sway_amplitude | 0.05000000074505806 | Decimal number | Strength of the sway movement. | 
| sway_frequency | 0.5 | Decimal number | Multiplier for the frequency of the sway movement. | 

## Samples

#### [Elder Guardian](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/elder_guardian.json)


```json
"minecraft:movement.sway": {}
```
