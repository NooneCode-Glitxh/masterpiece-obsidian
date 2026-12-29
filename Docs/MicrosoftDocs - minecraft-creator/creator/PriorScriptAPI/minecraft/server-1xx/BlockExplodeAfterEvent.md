---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockExplodeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockExplodeAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/BlockExplodeAfterEvent.md).

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding an explosion that has occurred for a specific block.

## Properties

### **explodedBlockPermutation**
`read-only explodedBlockPermutation: BlockPermutation;`

Description of the block that has exploded.

Type: [*BlockPermutation*](BlockPermutation.md)

### **source**
`read-only source?: Entity;`

Optional source of the explosion.

Type: [*Entity*](Entity.md)
