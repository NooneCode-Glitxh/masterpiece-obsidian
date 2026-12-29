---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DebugCylinder.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DebugCylinder Class

## Extends
- [*DebugShape*](DebugShape.md)

A debug shape class that represents a cylinder.

## Properties

### **height**
`height: number;`

The height of the cylinder.

Type: *number*

### **numSegments**
`numSegments: number;`

The number of segments used to approximate the circular cross-section of the cylinder. Bounds: [3, 128]

Type: *number*

Notes:
  - This property has a bounds of [`3`, `128`]

### **radii**
`radii: minecraftserver.Vector2;`

The radii of the cylinder's circular cross-section (x: bottom radius, y: top radius).

Type: [*@minecraft/server.Vector2*](../../../scriptapi/minecraft/server/Vector2.md)

## Methods
- [constructor](#constructor)

### **constructor**
`
new DebugCylinder(location: minecraftserver.DimensionLocation | minecraftserver.Vector3)
`

#### **Parameters**
- **location**: [*@minecraft/server.DimensionLocation*](../../../scriptapi/minecraft/server/DimensionLocation.md) | [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

**Returns** [*DebugCylinder*](DebugCylinder.md)
