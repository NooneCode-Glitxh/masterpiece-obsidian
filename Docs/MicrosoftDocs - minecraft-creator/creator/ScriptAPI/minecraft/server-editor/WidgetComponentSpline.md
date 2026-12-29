---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetComponentSpline.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetComponentSpline Class

## Extends
- [*WidgetComponentBase*](WidgetComponentBase.md)

## Properties

### **splineType**
`splineType: SplineType;`

Type: [*SplineType*](SplineType.md)

Notes:
  - This property can't be edited in restricted-execution mode.

## Methods
- [getControlPoints](#getcontrolpoints)
- [getInterpolatedPoints](#getinterpolatedpoints)
- [setControlPoints](#setcontrolpoints)

### **getControlPoints**
`
getControlPoints(): Widget[]
`

**Returns** [*Widget*](Widget.md)[]
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws *Error*, [*InvalidWidgetComponentError*](InvalidWidgetComponentError.md), [*InvalidWidgetError*](InvalidWidgetError.md)

### **getInterpolatedPoints**
`
getInterpolatedPoints(maxPointsPerControlSegment?: number): minecraftserver.Vector3[]
`

#### **Parameters**
- **maxPointsPerControlSegment**?: *number* = `null`

**Returns** [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)[]
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **setControlPoints**
`
setControlPoints(widgetList: Widget[]): void
`

#### **Parameters**
- **widgetList**: [*Widget*](Widget.md)[]
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
  - Throws [*InvalidWidgetComponentError*](InvalidWidgetComponentError.md), [*InvalidWidgetError*](InvalidWidgetError.md)
