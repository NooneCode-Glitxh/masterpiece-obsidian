---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockPistonComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockPistonComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/BlockPistonComponent.md).

## Extends
- [*BlockComponent*](BlockComponent.md)

When present, this block has piston-like behavior. Contains additional properties for discovering block piston state.

## Properties

### **isMoving**
`read-only isMoving: boolean;`

Whether the piston is in the process of expanding or retracting.

Type: *boolean*

Notes:
  - This property can throw errors when used.

### **state**
`read-only state: BlockPistonState;`

The current state of the piston.

Type: [*BlockPistonState*](BlockPistonState.md)

Notes:
  - This property can throw errors when used.

## Methods
- [getAttachedBlocks](#getattachedblocks)
- [getAttachedBlocksLocations](#getattachedblockslocations)

### **getAttachedBlocks**
`
getAttachedBlocks(): Block[]
`

Retrieves a set of blocks that this piston is connected with.

**Returns** [*Block*](Block.md)[]
  
Notes:
- This function can throw errors.

### **getAttachedBlocksLocations**
`
getAttachedBlocksLocations(): Vector3[]
`

Retrieves a set of block locations that this piston is connected with.

**Returns** [*Vector3*](Vector3.md)[]
  
Notes:
- This function can throw errors.

## Constants

### **componentId**
`static read-only componentId = "minecraft:piston";`

Type: *string*
