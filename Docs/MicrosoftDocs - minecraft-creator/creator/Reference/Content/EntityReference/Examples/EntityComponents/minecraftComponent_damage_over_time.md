---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_damage_over_time.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:damage_over_time

Applies defined amount of damage to the entity at specified intervals.


## Entity Damage Over Time Properties

|Name       |Default Value |Type |Description |Example Values |
|:----------|:-------------|:----|:-----------|:------------- |
| damage_per_hurt | 1 | Integer number | Amount of damage caused each hurt. | Dolphin: `1` | 
| time_between_hurt | 0 | Decimal number | Time in seconds between damage. | Vex: `1` | 

## Samples

#### [Dolphin](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/dolphin.json)


```json
"minecraft:damage_over_time": {
  "damage_per_hurt": 1,
  "time_between_hurt": 0
}
```

#### [Vex](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/vex.json)


```json
"minecraft:damage_over_time": {
  "damage_per_hurt": 1,
  "time_between_hurt": 1
}
```
