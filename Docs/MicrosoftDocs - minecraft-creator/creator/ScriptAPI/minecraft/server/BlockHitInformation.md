---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockHitInformation.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockHitInformation Interface

Contains more information for events where a block is hit.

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

Location relative to the bottom north-west corner of the block.

Type: [*Vector3*](Vector3.md)
