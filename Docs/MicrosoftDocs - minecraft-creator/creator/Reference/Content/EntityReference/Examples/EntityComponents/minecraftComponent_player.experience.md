---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_player.experience.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:player.experience

Defines how much experience each player action should take.


## Player Experience Properties

|Name       |Default Value |Type |Description |Example Values |
|:----------|:-------------|:----|:-----------|:------------- |
| max | 5 | Integer number | The maximum player experience of this entity. | Player: `1` | 
| value | 1 | Integer number | The initial value of the player experience. |  | 

## Samples

#### [Player](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/player.json)


```json
"minecraft:player.experience": {
  "max": 1,
  "value": 0
}
```
