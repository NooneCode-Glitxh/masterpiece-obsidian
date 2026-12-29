---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DebugLine.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DebugLine Class

## Extends
- [*DebugShape*](DebugShape.md)

## Classes that extend DebugLine
- [*DebugArrow*](DebugArrow.md)

A debug shape class that represents a line segment.

## Properties

### **endLocation**
`endLocation: minecraftserver.Vector3;`

The end location of the line segment. The final line will spawn between location and endLocation.

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

## Methods
- [constructor](#constructor)

### **constructor**
`
new DebugLine(location: minecraftserver.DimensionLocation | minecraftserver.Vector3, endLocation: minecraftserver.Vector3)
`

#### **Parameters**
- **location**: [*@minecraft/server.DimensionLocation*](../../../scriptapi/minecraft/server/DimensionLocation.md) | [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
- **endLocation**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

**Returns** [*DebugLine*](DebugLine.md)
