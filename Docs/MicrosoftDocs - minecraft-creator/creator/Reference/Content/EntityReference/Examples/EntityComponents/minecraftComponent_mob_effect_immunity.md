---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_mob_effect_immunity.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:mob_effect_immunity

Entities with this component will have an immunity to the provided mob effects.


## Mob Effect Immunity Properties

|Name       |Default Value |Type |Description |Example Values |
|:----------|:-------------|:----|:-----------|:------------- |
| mob_effects | *not set* | Array of strings | List of names of effects the entity is immune to. | Bogged: `["freezing"]`, Parched: `["freezing","weakness"]` | 

## Samples

#### [Bogged](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/bogged.json)


```json
"minecraft:mob_effect_immunity": {
  "mob_effects": [
    "freezing"
  ]
}
```

#### [Parched](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/parched.json)


```json
"minecraft:mob_effect_immunity": {
  "mob_effects": [
    "freezing",
    "weakness"
  ]
}
```
