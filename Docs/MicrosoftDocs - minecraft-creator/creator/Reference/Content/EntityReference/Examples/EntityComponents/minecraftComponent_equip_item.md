---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_equip_item.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:equip_item

The entity puts on the desired equipment.


## Equip Item Properties

|Name       |Default Value |Type |Description |Example Values |
|:----------|:-------------|:----|:-----------|:------------- |
| can_wear_armor | false | Boolean true/false | If true, the entity can pick up and wear armor items from the ground. |  | 
| excluded_items | *not set* | Array of [Excluded Items](#excluded-items) items | List of items that the entity should not equip. | Bogged: `[{"item":"minecraft:banner:15"},{"item":"minecraft:wolf_armor"},{"tags":"q.any_tag('minecraft:horse_armor', 'minecraft:nautilus_armor')"}]` | 

### Excluded Items

#### Excluded Item Properties

**JSON path:** `excluded_items`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| item | *not set* | String |  | 

## Samples

#### [Bogged](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/bogged.json)


```json
"minecraft:equip_item": {
  "excluded_items": [
    {
      "item": "minecraft:banner:15"
    },
    {
      "item": "minecraft:wolf_armor"
    },
    {
      "tags": "q.any_tag('minecraft:horse_armor', 'minecraft:nautilus_armor')"
    }
  ]
}
```
