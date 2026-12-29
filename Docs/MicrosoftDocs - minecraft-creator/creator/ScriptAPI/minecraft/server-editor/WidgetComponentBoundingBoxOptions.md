---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetComponentBoundingBoxOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetComponentBoundingBoxOptions Interface

## Extends
- [*WidgetComponentBaseOptions*](WidgetComponentBaseOptions.md)

## Properties

### **boundsOffset**
`boundsOffset?: minecraftserver.Vector3;`

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

### **enableResizeHandles**
`enableResizeHandles?: Axis;`

Type: [*Axis*](Axis.md)

### **hullColor**
`hullColor?: minecraftserver.RGBA;`

Type: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)

### **limit**
`limit?: WidgetComponentBoundingBoxLimit;`

Type: [*WidgetComponentBoundingBoxLimit*](WidgetComponentBoundingBoxLimit.md)

### **mirror**
`mirror?: minecraftserver.StructureMirrorAxis;`

Type: [*@minecraft/server.StructureMirrorAxis*](../../../scriptapi/minecraft/server/StructureMirrorAxis.md)

### **normalizedOrigin**
`normalizedOrigin?: minecraftserver.Vector3;`

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

### **outlineColor**
`outlineColor?: minecraftserver.RGBA;`

Type: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)

### **rotation**
`rotation?: minecraftserver.StructureRotation;`

Type: [*@minecraft/server.StructureRotation*](../../../scriptapi/minecraft/server/StructureRotation.md)

### **scaleMode**
`scaleMode?: WidgetGizmoScaleMode;`

Type: [*WidgetGizmoScaleMode*](WidgetGizmoScaleMode.md)

### **showWorldIntersections**
`showWorldIntersections?: boolean;`

Type: *boolean*

### **stateChangeEvent**
`stateChangeEvent?: (arg0: WidgetComponentBoundingBoxStateChangeEventParameters) => void;`

Type: (arg0: [*WidgetComponentBoundingBoxStateChangeEventParameters*](WidgetComponentBoundingBoxStateChangeEventParameters.md)) => *void*

### **visibleHull**
`visibleHull?: boolean;`

Type: *boolean*
