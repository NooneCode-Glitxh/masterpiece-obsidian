---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockPrecipitationInteractionsComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockPrecipitationInteractionsComponent Class

## Extends
- [*BlockComponent*](BlockComponent.md)

Represents a how a block interacts with precipitation (such as rain or snow).

## Methods
- [accumulatesSnow](#accumulatessnow)
- [isSnowLoggable](#issnowloggable)
- [obstructsRain](#obstructsrain)

### **accumulatesSnow**
`
accumulatesSnow(): boolean
`

Returns `true` if falling snow will accumulate naturally on the block. Returns `false` if snow will not accumulate on the block.

**Returns** *boolean*
  
Notes:
- This function can throw errors.
  - Throws [*LocationInUnloadedChunkError*](LocationInUnloadedChunkError.md), [*LocationOutOfWorldBoundariesError*](LocationOutOfWorldBoundariesError.md)

### **isSnowLoggable**
`
isSnowLoggable(): boolean
`

Returns `true` if this block can have snow within it, like a flower submerged in snow. Returns `false` if this block cannot have snow within it.

**Returns** *boolean*
  
Notes:
- This function can throw errors.
  - Throws [*LocationInUnloadedChunkError*](LocationInUnloadedChunkError.md), [*LocationOutOfWorldBoundariesError*](LocationOutOfWorldBoundariesError.md)

### **obstructsRain**
`
obstructsRain(): boolean
`

Returns `true` if rain will not go through the block. Returns `false` if rain should go through the block.

**Returns** *boolean*
  
Notes:
- This function can throw errors.
  - Throws [*LocationInUnloadedChunkError*](LocationInUnloadedChunkError.md), [*LocationOutOfWorldBoundariesError*](LocationOutOfWorldBoundariesError.md)

## Constants

### **componentId**
`static read-only componentId = "minecraft:precipitation_interactions";`

Type: *string*
