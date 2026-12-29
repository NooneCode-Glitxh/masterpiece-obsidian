---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PoiBlockInstance.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PoiBlockInstance Class

Describes a block point-of-interest instance returned by a query.

## Properties

### **position**
`read-only position: Vector3;`

Block position of this POI instance.

Type: [*Vector3*](Vector3.md)

### **tickets**
`read-only tickets: number;`

Number of tickets currently available to be claimed from this POI instance.

Type: *number*

### **type**
`read-only type: PoiBlockType;`

Type of this POI instance.

Type: [*PoiBlockType*](PoiBlockType.md)
