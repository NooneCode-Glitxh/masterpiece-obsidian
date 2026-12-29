---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ExplosionBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ExplosionBeforeEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ExplosionBeforeEvent.md).

## Extends
- [*ExplosionAfterEvent*](ExplosionAfterEvent.md)

Contains information regarding an explosion that has happened.

## Properties

### **cancel**
`cancel: boolean;`

If set to true, cancels the explosion event.

Type: *boolean*

## Methods
- [setImpactedBlocks](#setimpactedblocks)

### **setImpactedBlocks**
`
setImpactedBlocks(blocks: Block[]): void
`

Updates a collection of blocks impacted by this explosion event.

#### **Parameters**
- **blocks**: [*Block*](Block.md)[]
  
  New list of blocks that are impacted by this explosion.
