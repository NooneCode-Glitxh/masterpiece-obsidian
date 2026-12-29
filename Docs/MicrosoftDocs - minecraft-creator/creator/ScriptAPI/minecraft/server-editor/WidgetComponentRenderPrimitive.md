---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetComponentRenderPrimitive.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetComponentRenderPrimitive Class

## Extends
- [*WidgetComponentBase*](WidgetComponentBase.md)

## Properties

### **primitiveType**
`read-only primitiveType: PrimitiveType;`

Type: [*PrimitiveType*](PrimitiveType.md)

Notes:
  - This property can throw errors when used.
    - Throws [*InvalidWidgetComponentError*](InvalidWidgetComponentError.md), [*InvalidWidgetError*](InvalidWidgetError.md)

## Methods
- [setPrimitive](#setprimitive)

### **setPrimitive**
`
setPrimitive(primitive: WidgetComponentRenderPrimitiveTypeAxialSphere | WidgetComponentRenderPrimitiveTypeBox | WidgetComponentRenderPrimitiveTypeCone | WidgetComponentRenderPrimitiveTypeCuboid | WidgetComponentRenderPrimitiveTypeCylinder | WidgetComponentRenderPrimitiveTypeDisc | WidgetComponentRenderPrimitiveTypeEllipsoid | WidgetComponentRenderPrimitiveTypeLine | WidgetComponentRenderPrimitiveTypePyramid | WidgetComponentRenderPrimitiveTypeWireframeMesh): void
`

#### **Parameters**
- **primitive**: [*WidgetComponentRenderPrimitiveTypeAxialSphere*](WidgetComponentRenderPrimitiveTypeAxialSphere.md) | [*WidgetComponentRenderPrimitiveTypeBox*](WidgetComponentRenderPrimitiveTypeBox.md) | [*WidgetComponentRenderPrimitiveTypeCone*](WidgetComponentRenderPrimitiveTypeCone.md) | [*WidgetComponentRenderPrimitiveTypeCuboid*](WidgetComponentRenderPrimitiveTypeCuboid.md) | [*WidgetComponentRenderPrimitiveTypeCylinder*](WidgetComponentRenderPrimitiveTypeCylinder.md) | [*WidgetComponentRenderPrimitiveTypeDisc*](WidgetComponentRenderPrimitiveTypeDisc.md) | [*WidgetComponentRenderPrimitiveTypeEllipsoid*](WidgetComponentRenderPrimitiveTypeEllipsoid.md) | [*WidgetComponentRenderPrimitiveTypeLine*](WidgetComponentRenderPrimitiveTypeLine.md) | [*WidgetComponentRenderPrimitiveTypePyramid*](WidgetComponentRenderPrimitiveTypePyramid.md) | [*WidgetComponentRenderPrimitiveTypeWireframeMesh*](WidgetComponentRenderPrimitiveTypeWireframeMesh.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*InvalidWidgetComponentError*](InvalidWidgetComponentError.md), [*InvalidWidgetError*](InvalidWidgetError.md)
