---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/StructureCreateOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# StructureCreateOptions Interface

Provides additional options for [*@minecraft/server.StructureManager.createFromWorld*](../../../scriptapi/minecraft/server/StructureManager.md#createfromworld)

## Properties

### **includeBlocks**
`includeBlocks?: boolean;`

Whether blocks should be included in the structure. Defaults to true.

Type: *boolean*

### **includeEntities**
`includeEntities?: boolean;`

Whether entities should be included in the structure. Defaults to true.

Type: *boolean*

### **saveMode**
`saveMode?: StructureSaveMode;`

How the Structure should be saved. Defaults to StructureSaveMode.World.

Type: [*StructureSaveMode*](StructureSaveMode.md)
