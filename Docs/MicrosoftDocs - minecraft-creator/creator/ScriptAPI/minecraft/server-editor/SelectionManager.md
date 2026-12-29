---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/SelectionManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SelectionManager Class

The SelectionManager (accessible from the [*@minecraft/server-editor.ExtensionContext*](../../../scriptapi/minecraft/server-editor/ExtensionContext.md)) is responsible for the management of all [*@minecraft/server-editor.SelectionContainerVolume*](../../../scriptapi/minecraft/server-editor/SelectionContainerVolume.md) objects, and provides the user the ability to create new [*@minecraft/server-editor.SelectionContainerVolume*](../../../scriptapi/minecraft/server-editor/SelectionContainerVolume.md) objects for use within an extension.

## Properties

### **entity**
`read-only entity: SelectionContainerEntity;`

Type: [*SelectionContainerEntity*](SelectionContainerEntity.md)

### **volume**
`read-only volume: SelectionContainerVolume;`

Type: [*SelectionContainerVolume*](SelectionContainerVolume.md)

## Methods
- [deselectBlocks](#deselectblocks)
- [generateManifest](#generatemanifest)
- [getCurrentManifest](#getcurrentmanifest)
- [replaceBlocks](#replaceblocks)

### **deselectBlocks**
`
deselectBlocks(blockIdentifier: string): Promise<number>
`

#### **Parameters**
- **blockIdentifier**: *string*

**Returns** Promise&lt;*number*&gt;
  
Notes:
- This function can't be called in restricted-execution mode.

### **generateManifest**
`
generateManifest(): Promise<SelectionManifestData>
`

**Returns** Promise&lt;[*SelectionManifestData*](SelectionManifestData.md)&gt;
  
Notes:
- This function can't be called in restricted-execution mode.

### **getCurrentManifest**
`
getCurrentManifest(): SelectionManifestData | undefined
`

**Returns** [*SelectionManifestData*](SelectionManifestData.md) | *undefined*
  
Notes:
- This function can't be called in restricted-execution mode.

### **replaceBlocks**
`
replaceBlocks(fromBlockIdentifier: string, toBlockIdentifier: string): Promise<number>
`

#### **Parameters**
- **fromBlockIdentifier**: *string*
- **toBlockIdentifier**: *string*

**Returns** Promise&lt;*number*&gt;
  
Notes:
- This function can't be called in restricted-execution mode.
