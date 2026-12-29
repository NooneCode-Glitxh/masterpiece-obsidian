---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/SchemasReference/Schemas/minecraftSchema_block_reference_1.10.0.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Schema Documentation - block_reference:1.10.0

This schema corresponds to the custom block JSON files in the "blocks" folder of the resource pack.

```json
block_reference:1.10.0:{
    string "name"
    object "states"
    {
        bool "\w*:?\w+" : opt
        int "\w*:?\w+" : opt
        string "\w*:?\w+" : opt
    }
}
```
