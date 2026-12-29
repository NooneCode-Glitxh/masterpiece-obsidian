---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_movement.fly.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:movement.fly

This move control causes the mob to fly.


## Entity Fly Movement Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| max_turn | 30 | Decimal number | The maximum number in degrees the mob can turn per tick. | 
| speed_when_turning | 0.2 | Decimal number | Speed that the mob adjusts to when it has to turn quickly. | 
| start_speed | 0.1 | Decimal number | Initial speed of the mob when it starts gliding. | 

## Samples

#### [Parrot](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/parrot.json)


```json
"minecraft:movement.fly": {}
```
