---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityRaycastHit.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityRaycastHit Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityRaycastHit.md).

Contains information for entity raycast hit results.

## Properties

### **distance**
`distance: number;`

Distance from ray origin to entity bounds.

Type: *number*

### **entity**
`entity: Entity;`

Entity that was hit.

Type: [*Entity*](Entity.md)
