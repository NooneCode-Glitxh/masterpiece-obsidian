---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetComponentRenderPrimitiveTypeEllipsoid.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetComponentRenderPrimitiveTypeEllipsoid Class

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

### **radii**
`radii: minecraftserver.Vector3;`

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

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
new WidgetComponentRenderPrimitiveTypeEllipsoid(center: minecraftserver.Vector3, radii: minecraftserver.Vector3, color: minecraftserver.RGBA, rotation?: minecraftserver.Vector3, alpha?: number)
`

#### **Parameters**
- **center**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
- **radii**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
- **color**: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)
- **rotation**?: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md) = `null`
- **alpha**?: *number* = `null`

**Returns** [*WidgetComponentRenderPrimitiveTypeEllipsoid*](WidgetComponentRenderPrimitiveTypeEllipsoid.md)
