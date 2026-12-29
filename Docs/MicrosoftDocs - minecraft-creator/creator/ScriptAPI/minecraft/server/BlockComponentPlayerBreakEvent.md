---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockComponentPlayerBreakEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockComponentPlayerBreakEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information regarding a specific block being broken by a player.

## Properties

### **brokenBlockPermutation**
`read-only brokenBlockPermutation: BlockPermutation;`

Returns permutation information about this block before it was broken.

Type: [*BlockPermutation*](BlockPermutation.md)

### **player**
`read-only player?: Player;`

The player that broke this block.

Type: [*Player*](Player.md)
