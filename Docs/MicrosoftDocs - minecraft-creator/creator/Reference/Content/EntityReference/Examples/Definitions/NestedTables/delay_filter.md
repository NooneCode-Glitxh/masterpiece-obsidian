---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/Definitions/NestedTables/delay_filter.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:delay_filter

Allows players to set specific time delays before entities will spawn.

## Parameters

|Name |Default Value|Type |Description |
|:-----------|:-----------|:-----------|:-----------|
| max| 0 |Integer | The maximum delay that an entity spawns. |
| min| 0 |Integer | The minimum delay that an entity spawns. |
|identifier| "" | String| Required. The identifier of the entity that will spawn.|
|spawn_chance| 100 | Integer| The percent chance that this entity will spawn.|
