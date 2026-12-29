---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockComponentBlockBreakEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockComponentBlockBreakEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding a specific block being broken.

## Properties

### **blockDestructionSource**
`read-only blockDestructionSource?: Block;`

The block that caused destruction.

Type: [*Block*](Block.md)

### **brokenBlockPermutation**
`read-only brokenBlockPermutation: BlockPermutation;`

Returns permutation information about this block before it was broken.

Type: [*BlockPermutation*](BlockPermutation.md)

### **entitySource**
`read-only entitySource?: Entity;`

The Actor that caused destruction.

Type: [*Entity*](Entity.md)
