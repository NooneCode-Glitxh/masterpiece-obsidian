---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_game_event_movement_tracking.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:game_event_movement_tracking

Allows an entity to emit `entityMove`, `swim` and `flap` game events, depending on the block the entity is moving through. It is added by default to every mob. Add it again to override its behavior.


## Entity Game Event Movement Tracking Properties

|Name       |Default Value |Type |Description |Example Values |
|:----------|:-------------|:----|:-----------|:------------- |
| emit_flap | false | Boolean true/false | If true, the `flap` game event will be emitted when the entity moves through air. | Bat: `true` | 
| emit_move | true | Boolean true/false | If true, the `entityMove` game event will be emitted when the entity moves on ground or through a solid. |  | 
| emit_swim | true | Boolean true/false | If true, the `swim` game event will be emitted when the entity moves through a liquid. |  | 

## Samples

#### [Bat](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/bat.json)


```json
"minecraft:game_event_movement_tracking": {
  "emit_flap": true
}
```
