---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/JigsawPlaceOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# JigsawPlaceOptions Interface

Provides additional options for [*@minecraft/server.StructureManager.placeJigsaw*](../../../scriptapi/minecraft/server/StructureManager.md#placejigsaw).

## Properties

### **includeEntities**
`includeEntities?: boolean;`

Whether entities should be included in the structure. Defaults to true.

Type: *boolean*

### **keepJigsaws**
`keepJigsaws?: boolean;`

Whether the jigsaw blocks should be kept when generating the structure. Defaults to false.

Type: *boolean*

### **liquidSettings**
`liquidSettings?: LiquidSettings;`

Specifies how to handle waterloggable blocks overlapping with existing liquid. Defaults to `ApplyWaterlogging`.

Type: [*LiquidSettings*](LiquidSettings.md)
