---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DebugPyramid.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DebugPyramid Class

## Extends
- [*DebugShape*](DebugShape.md)

A debug shape class that represents a pyramid.

## Properties

### **depth**
`depth?: number;`

The depth of the pyramid's base.

Type: *number*

### **height**
`height: number;`

The height of the pyramid.

Type: *number*

### **width**
`width: number;`

The width of the pyramid's base.

Type: *number*

## Methods
- [constructor](#constructor)

### **constructor**
`
new DebugPyramid(location: minecraftserver.DimensionLocation | minecraftserver.Vector3)
`

#### **Parameters**
- **location**: [*@minecraft/server.DimensionLocation*](../../../scriptapi/minecraft/server/DimensionLocation.md) | [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

**Returns** [*DebugPyramid*](DebugPyramid.md)
