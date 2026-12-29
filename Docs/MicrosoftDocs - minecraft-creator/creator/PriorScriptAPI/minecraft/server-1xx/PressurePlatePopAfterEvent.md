---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PressurePlatePopAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PressurePlatePopAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PressurePlatePopAfterEvent.md).

## Extends
- [*BlockEvent*](BlockEvent.md)

Contains information related to changes to a pressure plate pop.

## Properties

### **previousRedstonePower**
`read-only previousRedstonePower: number;`

The redstone power of the pressure plate before it was popped.

Type: *number*

### **redstonePower**
`read-only redstonePower: number;`

The redstone power of the pressure plate at the time of the pop.

Type: *number*
