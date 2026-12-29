---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_item_controllable.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:item_controllable

Defines what items can be used to control this entity while ridden.


## Item Controllable Properties

|Name       |Default Value |Type |Description |Example Values |
|:----------|:-------------|:----|:-----------|:------------- |
| control_items | *not set* | Array of strings | List of items that can be used to control this entity while ridden. Can be a single string or an array of strings. | Pig: `"carrotOnAStick"`, Strider: `"warped_fungus_on_a_stick"` | 
| control_items (as String) | *not set* | String |  |  | 

## Samples

#### [Pig](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/pig.json)


```json
"minecraft:item_controllable": {
  "control_items": "carrotOnAStick"
}
```

#### [Strider](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/strider.json)


```json
"minecraft:item_controllable": {
  "control_items": "warped_fungus_on_a_stick"
}
```
