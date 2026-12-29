---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockVibrationPropertiesComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockVibrationPropertiesComponent Class

## Extends
- [*BlockComponent*](BlockComponent.md)

Represents the vibration properties of a block with a 'minecraft:vibration_properties' component.

## Methods
- [getCanDampenVibrations](#getcandampenvibrations)
- [getCanOccludeVibrations](#getcanoccludevibrations)

### **getCanDampenVibrations**
`
getCanDampenVibrations(): boolean
`

Gets whether this block can dampen vibrations. Vibrations that occur on this block will be discarded by this block if it can dampen vibrations. Returns false when the block does not define a 'minecraft:vibration_properties' component.

**Returns** *boolean* - Whether this block can dampen vibrations.
  
Notes:
- This function can throw errors.
  - Throws [*LocationInUnloadedChunkError*](LocationInUnloadedChunkError.md), [*LocationOutOfWorldBoundariesError*](LocationOutOfWorldBoundariesError.md)

### **getCanOccludeVibrations**
`
getCanOccludeVibrations(): boolean
`

Gets whether this block can occlude vibrations. Vibrations that pass through this block will be discarded if this block can occlude vibrations. Returns false when the block does not define a 'minecraft:vibration_properties' component.

**Returns** *boolean* - Whether this block can occlude vibrations.
  
Notes:
- This function can throw errors.
  - Throws [*LocationInUnloadedChunkError*](LocationInUnloadedChunkError.md), [*LocationOutOfWorldBoundariesError*](LocationOutOfWorldBoundariesError.md)

## Constants

### **componentId**
`static read-only componentId = "minecraft:vibration_properties";`

Type: *string*
