---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/Definitions/NestedTables/permute_type.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - Permute Type

Allows players to specify the permutations of an entity that will spawn.

## Parameters

|Name|Default Value |Type |Description |
|:-----------|:-----------|:-----------|:-----------|
|weight| *not set* |Integer | The percentage of 100 of a type of entity that should spawn. If there are multiple weights, they must add up to 100. |
|entity_type| *not set* |String | The type of entity to spawn. |
|guaranteed_count| *not set* | Integer|  Causes entities to spawn with a guaranteed_count before entities that do not have this spawn condition.|

## Example

```json
 "minecraft:permute_type": [
  {
    "weight": 100,
    "entity_type": "minecraft:pillager<minecraft:spawn_as_patrol_follower>"
  }
],
```

or

```json
 "minecraft:permute_type": [
  {
    "weight": 95
  },
  {
    "weight": 5,
    "entity_type": "minecraft:zombie_villager_v2"
  }
],
```

## Used By

- [Pillager Patrol](https://github.com/Mojang/bedrock-samples/blob/43ca2795c201b6fff53f38597c4d01f6c4593e1a/behavior_pack/spawn_rules/pillager_patrol.json#L43)
- [Zombie](https://github.com/Mojang/bedrock-samples/blob/43ca2795c201b6fff53f38597c4d01f6c4593e1a/behavior_pack/spawn_rules/zombie.json#L28)
