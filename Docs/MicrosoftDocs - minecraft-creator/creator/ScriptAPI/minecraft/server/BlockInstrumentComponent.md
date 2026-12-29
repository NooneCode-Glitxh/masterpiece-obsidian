---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockInstrumentComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockInstrumentComponent Class

## Extends
- [*BlockComponent*](BlockComponent.md)

Represents the instruments a block can have assigned to it's up and down faces.

## Methods
- [getInstrumentName](#getinstrumentname)
- [playInstrumentSound](#playinstrumentsound)

### **getInstrumentName**
`
getInstrumentName(face: Direction): string
`

A getter method to get the name of an instrument for a given valid face Direction.

#### **Parameters**
- **face**: [*Direction*](Direction.md)
  
  the face Direction to get the instrument name for.

**Returns** *string* - Returns the name of the instrument for a given valid face Direction.
  
Notes:
- This function can throw errors.
  - Throws [*@minecraft/common.InvalidArgumentError*](../../../scriptapi/minecraft/common/InvalidArgumentError.md), [*LocationInUnloadedChunkError*](LocationInUnloadedChunkError.md), [*LocationOutOfWorldBoundariesError*](LocationOutOfWorldBoundariesError.md)

### **playInstrumentSound**
`
playInstrumentSound(face: Direction, soundOptions?: WorldSoundOptions): void
`

plays the instrument sound for a given valid face Direction at the components block location using optional WorldSoundOptions.

#### **Parameters**
- **face**: [*Direction*](Direction.md)
  
  the face Direction for which instrument sound to play.
- **soundOptions**?: [*WorldSoundOptions*](WorldSoundOptions.md) = `null`
  
  optional WorldSoundOptions to use when playing the insturment sound; if omitted the default values are used.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*@minecraft/common.InvalidArgumentError*](../../../scriptapi/minecraft/common/InvalidArgumentError.md), [*LocationInUnloadedChunkError*](LocationInUnloadedChunkError.md), [*LocationOutOfWorldBoundariesError*](LocationOutOfWorldBoundariesError.md)

## Constants

### **componentId**
`static read-only componentId = "minecraft:instrument_sound";`

Type: *string*
