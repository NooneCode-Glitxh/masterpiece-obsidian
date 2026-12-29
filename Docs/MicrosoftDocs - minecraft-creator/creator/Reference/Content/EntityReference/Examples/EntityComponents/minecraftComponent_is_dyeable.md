---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_is_dyeable.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:is_dyeable

Allows dyes to be used on this entity to change its color.


## Is Dyeable Properties

|Name       |Default Value |Type |Description |Example Values |
|:----------|:-------------|:----|:-----------|:------------- |
| interact_text | *not set* | String | The text that will display when interacting with this entity with a dye when playing with Touch-screen controls. | Sheep: `"action.interact.dye"` | 

## Samples

#### [Sheep](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/sheep.json)


```json
"minecraft:is_dyeable": {
  "interact_text": "action.interact.dye"
}
```
