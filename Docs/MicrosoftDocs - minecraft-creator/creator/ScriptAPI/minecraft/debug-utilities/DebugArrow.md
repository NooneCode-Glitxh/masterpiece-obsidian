---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DebugArrow.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DebugArrow Class

## Extends
- [*DebugLine*](DebugLine.md)

The length of the arrow's head/tip.

## Properties

### **headLength**
`headLength: number;`

Adds a new debug shape to the world.

Type: *number*

### **headRadius**
`headRadius: number;`

The radius of the arrow's head/tip.

Type: *number*

### **headSegments**
`headSegments: number;`

The number of segments for the base circle of the arrow's head/tip (default: 4).

Type: *number*

Notes:
  - This property has a bounds of [`3`, `128`]

## Methods
- [constructor](#constructor)

### **constructor**
`
new DebugArrow(location: minecraftserver.DimensionLocation | minecraftserver.Vector3, endLocation: minecraftserver.Vector3)
`

#### **Parameters**
- **location**: [*@minecraft/server.DimensionLocation*](../../../scriptapi/minecraft/server/DimensionLocation.md) | [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
- **endLocation**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

**Returns** [*DebugArrow*](DebugArrow.md)
