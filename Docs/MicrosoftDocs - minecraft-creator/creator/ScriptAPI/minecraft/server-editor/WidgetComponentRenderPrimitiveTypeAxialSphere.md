---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetComponentRenderPrimitiveTypeAxialSphere.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetComponentRenderPrimitiveTypeAxialSphere Class

## Extends
- [*WidgetComponentRenderPrimitiveTypeBase*](WidgetComponentRenderPrimitiveTypeBase.md)

## Properties

### **center**
`center: minecraftserver.Vector3;`

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

Notes:
  - This property can't be edited in restricted-execution mode.

### **color**
`color?: minecraftserver.RGBA;`

Type: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)

Notes:
  - This property can't be edited in restricted-execution mode.

### **radius**
`radius: number;`

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

## Methods
- [constructor](#constructor)

### **constructor**
`
new WidgetComponentRenderPrimitiveTypeAxialSphere(center: minecraftserver.Vector3, radius: number, color?: minecraftserver.RGBA)
`

#### **Parameters**
- **center**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
- **radius**: *number*
- **color**?: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md) = `null`

**Returns** [*WidgetComponentRenderPrimitiveTypeAxialSphere*](WidgetComponentRenderPrimitiveTypeAxialSphere.md)
