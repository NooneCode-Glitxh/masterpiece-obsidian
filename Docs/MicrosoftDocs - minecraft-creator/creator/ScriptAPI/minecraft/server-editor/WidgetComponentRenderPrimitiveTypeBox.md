---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetComponentRenderPrimitiveTypeBox.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetComponentRenderPrimitiveTypeBox Class

## Extends
- [*WidgetComponentRenderPrimitiveTypeBase*](WidgetComponentRenderPrimitiveTypeBase.md)

## Properties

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

### **size**
`size?: minecraftserver.Vector3;`

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

Notes:
  - This property can't be edited in restricted-execution mode.

## Methods
- [constructor](#constructor)

### **constructor**
`
new WidgetComponentRenderPrimitiveTypeBox(center: minecraftserver.Vector3, color: minecraftserver.RGBA, size?: minecraftserver.Vector3)
`

#### **Parameters**
- **center**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
- **color**: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)
- **size**?: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md) = `null`

**Returns** [*WidgetComponentRenderPrimitiveTypeBox*](WidgetComponentRenderPrimitiveTypeBox.md)
