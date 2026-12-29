---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/SpawnRulesReference/Examples/SpawnRulesComponents/spawn_permutetype.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Spawn Rules Documentation - minecraft:spawn_permutetype

Weighted spawn permutation that selects which entity variant to spawn. Each permutation has an entity identifier and weight—the game randomly chooses between permutations based on relative weights when the spawn rule activates. Creates natural mob variety in spawn distributions.


## Spawn PermuteType Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| entity_type |  | String | Permutation to spawn when selected | 
| min_guaranteed | 0 | Integer number | The minimum number of this permutation to spawn | 
| weight | *not set* | Integer number | The ratio of all of the entities that are in the permutation | 