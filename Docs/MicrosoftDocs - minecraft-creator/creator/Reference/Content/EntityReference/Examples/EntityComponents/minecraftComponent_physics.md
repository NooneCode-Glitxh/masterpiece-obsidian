---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_physics.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:physics

Defines physics properties of an actor, including if it is affected by gravity or if it collides with objects.


## Entity Physics Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| has_collision | true | Boolean true/false | Whether or not the entity collides with things. | 
| has_gravity | true | Boolean true/false | Whether or not the entity is affected by gravity. | 
| push_towards_closest_space | false | Boolean true/false | Whether or not the entity should be pushed towards the nearest open area when stuck inside a block. | 

## Samples

#### [Area Effect Cloud](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/area_effect_cloud.json)


```json
"minecraft:physics": {
  "has_collision": false
}
```

#### [Armor Stand](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/armor_stand.json)


```json
"minecraft:physics": {}
```
