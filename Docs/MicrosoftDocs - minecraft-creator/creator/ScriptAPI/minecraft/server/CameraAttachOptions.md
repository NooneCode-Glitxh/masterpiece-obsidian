---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/CameraAttachOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CameraAttachOptions Interface

Used to attach the camera to a non player entity.

## Properties

### **entity**
`entity: Entity;`

Set a non player entity for the camera to target.

Type: [*Entity*](Entity.md)

### **locator**
`locator: EntityAttachPoint;`

The location of the entity that you want to target (eg. head, feet, eyes).

Type: [*EntityAttachPoint*](EntityAttachPoint.md)
