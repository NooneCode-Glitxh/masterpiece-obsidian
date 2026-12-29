---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DebugBox.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DebugBox Class

## Extends
- [*DebugShape*](DebugShape.md)

A debug shape class that represents a box or cuboid.

## Properties

### **bound**
`bound: minecraftserver.Vector3;`

The bounding box of the shape. The final box will be this bound multiplied by the shape's scale.

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

## Methods
- [constructor](#constructor)

### **constructor**
`
new DebugBox(location: minecraftserver.DimensionLocation | minecraftserver.Vector3)
`

#### **Parameters**
- **location**: [*@minecraft/server.DimensionLocation*](../../../scriptapi/minecraft/server/DimensionLocation.md) | [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

**Returns** [*DebugBox*](DebugBox.md)
