---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/Definitions/NestedTables/disallow_spawns_in_bubble.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:disallow_spawns_in_bubble

Allows creators to keep entities from spawning in bubbles.

## Example

```json
{
  "format_version": "1.8.0",
  "minecraft:spawn_rules": {
    "description": {
      "identifier": "minecraft:axolotl",
      "population_control": "water_animal"
    },
    "conditions": [
      {
        "minecraft:spawns_underground": {},
        "minecraft:spawns_underwater": {},
        "minecraft:disallow_spawns_in_bubble": {},
        "minecraft:weight": {
          "default": 10
        },
        "minecraft:density_limit": {
          "underground": 5
        },
        "minecraft:spawns_on_block_filter": "minecraft:clay",
        "minecraft:herd": {
          "min_size": 4,
          "max_size": 6,
          "event": "minecraft:entity_born",
          "event_skip_count": 2
        },
        "minecraft:biome_filter": {
          "test": "has_biome_tag",
          "operator": "==",
          "value": "lush_caves"
        }
      }
    ]
  }
}
```
