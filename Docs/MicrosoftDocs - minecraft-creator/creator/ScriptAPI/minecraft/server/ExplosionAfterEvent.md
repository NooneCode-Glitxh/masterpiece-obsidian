---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ExplosionAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ExplosionAfterEvent Class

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
