---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetComponentRenderPrimitiveTypeCone.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetComponentRenderPrimitiveTypeCone Class

## Extends
- [*WidgetComponentRenderPrimitiveTypeBase*](WidgetComponentRenderPrimitiveTypeBase.md)

## Properties

### **alpha**
`alpha?: number;`

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

### **center**
`center: minecraftserver.Vector3;`

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

Notes:
  - This property can't be edited in restricted-execution mode.

### **color**
`color: minecraftserver.RGBA;`

Type: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)

Notes:
  - This property can't be edited in restricted-execution mode.

### **height**
`height: number;`

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

### **numSegments**
`numSegments?: number;`

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

### **radiusX**
`radiusX: number;`

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

### **radiusZ**
`radiusZ: number;`

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

### **rotation**
`rotation?: minecraftserver.Vector3;`

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

Notes:
  - This property can't be edited in restricted-execution mode.

## Methods
- [constructor](#constructor)

### **constructor**
`
new WidgetComponentRenderPrimitiveTypeCone(center: minecraftserver.Vector3, radiusX: number, radiusZ: number, height: number, color: minecraftserver.RGBA, numSegments?: number, rotation?: minecraftserver.Vector3, alpha?: number)
`

#### **Parameters**
- **center**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
- **radiusX**: *number*
- **radiusZ**: *number*
- **height**: *number*
- **color**: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)
- **numSegments**?: *number* = `null`
- **rotation**?: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md) = `null`
- **alpha**?: *number* = `null`

**Returns** [*WidgetComponentRenderPrimitiveTypeCone*](WidgetComponentRenderPrimitiveTypeCone.md)
