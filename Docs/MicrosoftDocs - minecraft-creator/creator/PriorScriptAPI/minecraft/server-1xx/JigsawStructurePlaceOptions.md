---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/JigsawStructurePlaceOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# JigsawStructurePlaceOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/JigsawStructurePlaceOptions.md).

Provides additional options for [*@minecraft/server.StructureManager.placeJigsawStructure*](../../../priorscriptapi/minecraft/server-1xx/StructureManager.md#placejigsawstructure).

## Properties

### **ignoreStartHeight**
`ignoreStartHeight?: boolean;`

Whether the start height defined in the jigsaw structure definition should be ignored and overridden with the specified y coordinate. Defaults to false.

Type: *boolean*

### **includeEntities**
`includeEntities?: boolean;`

Whether entities should be included in the structure. Defaults to true.

Type: *boolean*

### **keepJigsaws**
`keepJigsaws?: boolean;`

Whether the jigsaw blocks should be kept when generating the structure. Defaults to false.

Type: *boolean*
