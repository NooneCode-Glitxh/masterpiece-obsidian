---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_raid_trigger.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:raid_trigger

Attempts to trigger a raid at the entity's location.


## Raid Trigger Properties

|Name       |Default Value |Type |Description |Example Values |
|:----------|:-------------|:----|:-----------|:------------- |
| minecraft:raid_trigger | *not set* | [Raid Trigger](#raid-trigger) item |  | Player: `{"triggered_event":{"event":"minecraft:remove_raid_trigger","target":"self"}}` | 
| triggered_event | *not set* | [Minecraft Event Trigger](../Definitions/NestedTables/triggers.md) | Event to run when a raid is triggered on the village. |  | 

### Raid Trigger

## Samples

#### [Player](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/player.json)


```json
"minecraft:raid_trigger": {
  "minecraft:raid_trigger": {
    "triggered_event": {
      "event": "minecraft:remove_raid_trigger",
      "target": "self"
    }
  }
}
```
