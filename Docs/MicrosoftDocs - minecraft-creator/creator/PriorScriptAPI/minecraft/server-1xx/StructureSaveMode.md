---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/StructureSaveMode.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# StructureSaveMode Enumeration (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/StructureSaveMode.md).

Specifies how a structure should be saved.

## Constants
### **Memory**
`Memory = "Memory"`

The structure will be temporarily saved to memory. The structure will persist until the world is shut down.
### **World**
`World = "World"`

The structure will be saved to the world file and persist between world loads. A saved structure can be removed from the world via @minecraft/server.StructureManager.delete.
