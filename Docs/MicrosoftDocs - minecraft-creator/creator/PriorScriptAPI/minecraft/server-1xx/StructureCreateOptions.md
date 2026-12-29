---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/StructureCreateOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# StructureCreateOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/StructureCreateOptions.md).

Provides additional options for [*@minecraft/server.StructureManager.createFromWorld*](../../../priorscriptapi/minecraft/server-1xx/StructureManager.md#createfromworld)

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
