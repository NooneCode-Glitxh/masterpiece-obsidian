---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetGizmoRotationEventType.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetGizmoRotationEventType Enumeration

The points in the lifecycle of a rotation ring drag that are reported to a rotation state change handler.

## Constants
### **Cancelled**
`Cancelled = "Cancelled"`

The drag ended without completing, so the consumer should roll back to the rotation it had when the ring was grabbed. Reported once.
### **Grabbed**
`Grabbed = "Grabbed"`

The player grabbed a rotation ring and started a drag. Reported once, with zero delta and zero total.
### **Moved**
`Moved = "Moved"`

The drag moved around the ring. Reported any number of times between the grab and the terminal event.
### **Released**
`Released = "Released"`

The player let go of the ring and the drag completed. Reported once, with zero delta and the final accumulated total from the drag.
