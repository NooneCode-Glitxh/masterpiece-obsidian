---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DebugCone.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DebugCone Class

## Extends
- [*DebugShape*](DebugShape.md)

A debug shape class that represents a cone.

## Properties

### **height**
`height: number;`

The height of the cone.

Type: *number*

### **numSegments**
`numSegments: number;`

The number of segments used to approximate the circular base of the cone. Bounds: [3, 128]

Type: *number*

Notes:
  - This property has a bounds of [`3`, `128`]

### **radii**
`radii: minecraftserver.Vector2;`

The radii of the cone's circular base (x: bottom radius, y: top radius).

Type: [*@minecraft/server.Vector2*](../../../scriptapi/minecraft/server/Vector2.md)

## Methods
- [constructor](#constructor)

### **constructor**
`
new DebugCone(location: minecraftserver.DimensionLocation | minecraftserver.Vector3)
`

#### **Parameters**
- **location**: [*@minecraft/server.DimensionLocation*](../../../scriptapi/minecraft/server/DimensionLocation.md) | [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

**Returns** [*DebugCone*](DebugCone.md)
