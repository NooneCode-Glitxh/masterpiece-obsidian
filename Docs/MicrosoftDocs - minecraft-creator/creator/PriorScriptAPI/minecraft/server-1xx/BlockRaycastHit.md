---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockRaycastHit.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockRaycastHit Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/BlockRaycastHit.md).

Contains information for block raycast hit results.

## Properties

### **block**
`block: Block;`

Block that was hit.

Type: [*Block*](Block.md)

### **face**
`face: Direction;`

Face of the block that was hit.

Type: [*Direction*](Direction.md)

### **faceLocation**
`faceLocation: Vector3;`

Hit location relative to the bottom north-west corner of the block.

Type: [*Vector3*](Vector3.md)
