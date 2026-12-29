---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/EditorStructureCreateOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EditorStructureCreateOptions Interface

Options used when creating an EditorStructure from a volume in the world.

## Properties

### **dimension**
`dimension?: minecraftserver.Dimension;`

Optional dimension to capture from. Defaults to the Editor player's current dimension.

Type: [*@minecraft/server.Dimension*](../../../scriptapi/minecraft/server/Dimension.md)

### **includeBlocks**
`includeBlocks?: boolean;`

Whether blocks in the source volume should be captured into the structure. Defaults to true.

Type: *boolean*

### **includeEntities**
`includeEntities?: boolean;`

Whether entities in the source volume should be captured into the structure. Defaults to true.

Type: *boolean*
