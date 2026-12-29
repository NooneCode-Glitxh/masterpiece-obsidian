---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/CameraTargetOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CameraTargetOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/CameraTargetOptions.md).

Used to target an entity with a free camera.

## Properties

### **offsetFromTargetCenter**
`offsetFromTargetCenter?: Vector3;`

Set an <x, y, z> offset from the target entity's center.

Type: [*Vector3*](Vector3.md)

### **targetEntity**
`targetEntity: Entity;`

The singular entity you want to target.

Type: [*Entity*](Entity.md)
