---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/StructureAnimationMode.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# StructureAnimationMode Enumeration (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/StructureAnimationMode.md).

Specifies how structure blocks should be animated when a structure is placed.

## Constants
### **Blocks**
`Blocks = "Blocks"`

Blocks will be randomly placed one at at time. Use @minecraft/server.StructurePlaceOptions.animationSeconds to control how long it takes for all blocks to be placed.
### **Layers**
`Layers = "Layers"`

Blocks will be placed one layer at a time from bottom to top. Use @minecraft/server.StructurePlaceOptions.animationSeconds to control how long it takes for all blocks to be placed.
### **None**
`None = "None"`

All blocks will be placed immediately.
