---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/Definitions/NestedTables/spawn_event.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:spawn_event

Event related to the spawning of an entity.

## Example

A stray that spawns in running `change_to_skeleton`, as used [here](https://github.com/Mojang/bedrock-samples/blob/43ca2795c201b6fff53f38597c4d01f6c4593e1a/behavior_pack/spawn_rules/stray.json#L18)

```json
"minecraft:spawn_event": {
    "event": "change_to_skeleton"
},
```
