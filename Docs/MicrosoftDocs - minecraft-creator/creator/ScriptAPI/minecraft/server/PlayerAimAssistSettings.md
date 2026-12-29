---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerAimAssistSettings.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerAimAssistSettings Interface

Settings relating to a player's aim-assist targeting.

## Properties

### **distance**
`distance?: number;`

The view distance limit to use for aim-assist targeting.

Type: *number*

### **presetId**
`presetId: string;`

The Id of the aim-assist preset to activate. Must have a namespace.

Type: *string*

### **targetMode**
`targetMode?: AimAssistTargetMode;`

The mode to use for aim-assist targeting.

Type: [*AimAssistTargetMode*](AimAssistTargetMode.md)

### **viewAngle**
`viewAngle?: Vector2;`

The view angle limit to use for aim-assist targeting.

Type: [*Vector2*](Vector2.md)
