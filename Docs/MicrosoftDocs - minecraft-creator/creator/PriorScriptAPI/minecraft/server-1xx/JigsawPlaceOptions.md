---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/JigsawPlaceOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# JigsawPlaceOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/JigsawPlaceOptions.md).

Provides additional options for [*@minecraft/server.StructureManager.placeJigsaw*](../../../priorscriptapi/minecraft/server-1xx/StructureManager.md#placejigsaw).

## Properties

### **includeEntities**
`includeEntities?: boolean;`

Whether entities should be included in the structure. Defaults to true.

Type: *boolean*

### **keepJigsaws**
`keepJigsaws?: boolean;`

Whether the jigsaw blocks should be kept when generating the structure. Defaults to false.

Type: *boolean*
