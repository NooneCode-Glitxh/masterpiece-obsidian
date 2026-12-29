---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/EditorStructureManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EditorStructureManager Class

Manages Editor structures in the project and connected sources.

## Methods
- [createEmpty](#createempty)
- [createFromClipboardItem](#createfromclipboarditem)
- [createFromWorld](#createfromworld)
- [deleteStructure](#deletestructure)
- [getExistingTags](#getexistingtags)
- [getStructure](#getstructure)
- [searchStructures](#searchstructures)

### **createEmpty**
`
createEmpty(fullName: string, size: minecraftserver.Vector3): EditorStructure
`

#### **Parameters**
- **fullName**: *string*
- **size**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

**Returns** [*EditorStructure*](EditorStructure.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **createFromClipboardItem**
`
createFromClipboardItem(item: ClipboardItem, fullName: string): EditorStructure
`

#### **Parameters**
- **item**: [*ClipboardItem*](ClipboardItem.md)
- **fullName**: *string*

**Returns** [*EditorStructure*](EditorStructure.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **createFromWorld**
`
createFromWorld(fullName: string, source: minecraftserver.BlockVolumeBase | RelativeVolumeListBlockVolume, options?: EditorStructureCreateOptions): EditorStructure
`

Creates a new Editor project structure by capturing blocks and/or entities from a world volume.

#### **Parameters**
- **fullName**: *string*
  
  Namespaced identifier for the new structure (for example, 'mystructure:example').
- **source**: [*@minecraft/server.BlockVolumeBase*](../../../scriptapi/minecraft/server/BlockVolumeBase.md) | [*RelativeVolumeListBlockVolume*](RelativeVolumeListBlockVolume.md)
  
  The block volume in the world to capture into the structure.
- **options**?: [*EditorStructureCreateOptions*](EditorStructureCreateOptions.md) = `null`
  
  Optional settings controlling block/entity inclusion and target dimension.

**Returns** [*EditorStructure*](EditorStructure.md) - The newly created EditorStructure.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws *Error*, [*@minecraft/common.InvalidArgumentError*](../../../scriptapi/minecraft/common/InvalidArgumentError.md)

### **deleteStructure**
`
deleteStructure(id: string): void
`

#### **Parameters**
- **id**: *string*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **getExistingTags**
`
getExistingTags(): string[]
`

**Returns** *string*[]
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **getStructure**
`
getStructure(id: string): EditorStructure
`

#### **Parameters**
- **id**: *string*

**Returns** [*EditorStructure*](EditorStructure.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **searchStructures**
`
searchStructures(options?: EditorStructureSearchOptions): EditorStructure[]
`

#### **Parameters**
- **options**?: [*EditorStructureSearchOptions*](EditorStructureSearchOptions.md) = `null`

**Returns** [*EditorStructure*](EditorStructure.md)[]
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
