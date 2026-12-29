---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ExplosionAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ExplosionAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ExplosionAfterEvent.md).

## Classes that extend ExplosionAfterEvent
- [*ExplosionBeforeEvent*](ExplosionBeforeEvent.md)

Contains information regarding an explosion that has happened.

## Properties

### **dimension**
`read-only dimension: Dimension;`

Dimension where the explosion has occurred.

Type: [*Dimension*](Dimension.md)

### **source**
`read-only source?: Entity;`

Optional source of the explosion.

Type: [*Entity*](Entity.md)

## Methods
- [getImpactedBlocks](#getimpactedblocks)

### **getImpactedBlocks**
`
getImpactedBlocks(): Block[]
`

A collection of blocks impacted by this explosion event.

**Returns** [*Block*](Block.md)[]
