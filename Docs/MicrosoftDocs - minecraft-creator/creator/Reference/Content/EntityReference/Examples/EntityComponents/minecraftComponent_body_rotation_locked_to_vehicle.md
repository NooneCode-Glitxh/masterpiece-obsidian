---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_body_rotation_locked_to_vehicle.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:body_rotation_locked_to_vehicle

Causes the entity's body rotation to match their vehicle's facing direction.

> [!Note]
> In 1.21.130 this component was renamed to `minecraft:rotation_locked_to_vehicle`, which now locks both body and overall entity rotation to the vehicle. Existing usages should migrate to the new identifier.


## Samples

#### [Drowned](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/drowned.json)


```json
"minecraft:body_rotation_locked_to_vehicle": {}
```
