---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PressurePlatePushAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PressurePlatePushAfterEvent Class

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information related to changes to a pressure plate push.

## Properties

### **previousRedstonePower**
`read-only previousRedstonePower: number;`

The redstone power of the pressure plate before it was pushed.

Type: *number*

### **redstonePower**
`read-only redstonePower: number;`

The redstone power of the pressure plate at the time of the push.

Type: *number*

### **source**
`read-only source: Entity;`

Source that triggered the pressure plate push.

Type: [*Entity*](Entity.md)
