---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetGizmoRotationEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetGizmoRotationEvent Class

A single point in the lifecycle of a rotation ring drag, delivered to the handler registered with [*@minecraft/server-editor.WidgetGizmoRotation.setStateChangeEvent*](../../../scriptapi/minecraft/server-editor/WidgetGizmoRotation.md#setstatechangeevent). All angles it reports are in degrees.

## Properties

### **axis**
`read-only axis: Axis;`

The world axis of the ring being dragged. The value is exactly one of `Axis.X`, `Axis.Y`, or `Axis.Z`. Every event in one drag reports the same axis.

Type: [*Axis*](Axis.md)

### **component**
`read-only component: WidgetComponentGizmo;`

The gizmo component that produced this rotation event.

Type: [*WidgetComponentGizmo*](WidgetComponentGizmo.md)

### **deltaDegrees**
`read-only deltaDegrees: number;`

The signed change in rotation, in degrees, since the previous event of this drag. Only `Moved` events carry an incremental delta. It is zero on `Grabbed`, `Released`, and `Cancelled` events and is measured with the right-hand rule about the positive direction of `axis`.

Type: *number*

### **eventType**
`read-only eventType: WidgetGizmoRotationEventType;`

Which point in the drag this event reports.

Type: [*WidgetGizmoRotationEventType*](WidgetGizmoRotationEventType.md)

### **totalDegrees**
`read-only totalDegrees: number;`

The signed rotation accumulated, in degrees, since the drag was grabbed. It is zero on the `Grabbed` event, is measured with the right-hand rule about the positive direction of `axis`, and is not wrapped, so a drag of several turns keeps growing past a full circle.

Type: *number*

### **widget**
`read-only widget: Widget;`

The widget that owns the gizmo which produced this rotation event.

Type: [*Widget*](Widget.md)
