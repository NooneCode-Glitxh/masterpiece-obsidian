---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DebugEllipsoid.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DebugEllipsoid Class

## Extends
- [*DebugShape*](DebugShape.md)

A debug shape class that represents an ellipsoid.

## Properties

### **radii**
`radii: minecraftserver.Vector3;`

The radii of the ellipsoid along each axis (x, y, z).

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

### **segmentsPerAxis**
`segmentsPerAxis: number;`

The number of segments used to approximate the ellipsoid per axis. Bounds: [3, 128]

Type: *number*

Notes:
  - This property has a bounds of [`3`, `128`]

## Methods
- [constructor](#constructor)

### **constructor**
`
new DebugEllipsoid(location: minecraftserver.DimensionLocation | minecraftserver.Vector3)
`

#### **Parameters**
- **location**: [*@minecraft/server.DimensionLocation*](../../../scriptapi/minecraft/server/DimensionLocation.md) | [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

**Returns** [*DebugEllipsoid*](DebugEllipsoid.md)
