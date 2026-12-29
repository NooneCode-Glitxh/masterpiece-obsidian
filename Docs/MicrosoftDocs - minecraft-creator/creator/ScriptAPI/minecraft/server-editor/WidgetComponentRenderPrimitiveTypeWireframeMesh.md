---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetComponentRenderPrimitiveTypeWireframeMesh.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetComponentRenderPrimitiveTypeWireframeMesh Class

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

### **meshId**
`meshId: string;`

Type: *string*

Notes:
  - This property can't be edited in restricted-execution mode.

### **rotation**
`rotation?: minecraftserver.Vector3;`

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

Notes:
  - This property can't be edited in restricted-execution mode.

### **scale**
`scale?: minecraftserver.Vector3;`

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

Notes:
  - This property can't be edited in restricted-execution mode.

## Methods
- [constructor](#constructor)

### **constructor**
`
new WidgetComponentRenderPrimitiveTypeWireframeMesh(center: minecraftserver.Vector3, meshId: string, color: minecraftserver.RGBA, options?: WireframeMeshOptions)
`

#### **Parameters**
- **center**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
- **meshId**: *string*
- **color**: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)
- **options**?: [*WireframeMeshOptions*](WireframeMeshOptions.md) = `null`

**Returns** [*WidgetComponentRenderPrimitiveTypeWireframeMesh*](WidgetComponentRenderPrimitiveTypeWireframeMesh.md)
