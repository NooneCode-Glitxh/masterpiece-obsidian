---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetCreateOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetCreateOptions Interface

## Properties

### **bindPositionToBlockCursor**
`bindPositionToBlockCursor?: boolean;`

Type: *boolean*

### **collisionOffset**
`collisionOffset?: minecraftserver.Vector3;`

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

### **collisionRadius**
`collisionRadius?: number;`

Type: *number*

### **collisionType**
`collisionType?: WidgetCollisionType;`

Type: [*WidgetCollisionType*](WidgetCollisionType.md)

### **dimensionId**
`dimensionId?: string;`

Type: *string*

### **ignoreEditorModeVisibilityOverride**
`ignoreEditorModeVisibilityOverride?: boolean;`

Type: *boolean*

### **lockToSurface**
`lockToSurface?: boolean;`

Type: *boolean*

### **selectable**
`selectable?: boolean;`

Type: *boolean*

### **snapToBlockLocation**
`snapToBlockLocation?: boolean;`

Type: *boolean*

### **stateChangeEvent**
`stateChangeEvent?: (arg0: WidgetStateChangeEventData) => void;`

Type: (arg0: [*WidgetStateChangeEventData*](WidgetStateChangeEventData.md)) => *void*

### **visible**
`visible?: boolean;`

Type: *boolean*

### **widgetName**
`widgetName?: string;`

Type: *string*

### **worldBoundsMax**
`worldBoundsMax?: minecraftserver.Vector3;`

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

### **worldBoundsMin**
`worldBoundsMin?: minecraftserver.Vector3;`

Type: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
