---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/CameraFixedBoomOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CameraFixedBoomOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/CameraFixedBoomOptions.md).

Options to control pivot points and offsets of the third person boom preset.

## Properties

### **entityOffset**
`entityOffset?: Vector3;`

Changes the pivot point to be <x, y, z> away from the player.

Type: [*Vector3*](Vector3.md)

### **viewOffset**
`viewOffset?: Vector2;`

Offsets the camera from center by <x, y>.

Type: [*Vector2*](Vector2.md)
