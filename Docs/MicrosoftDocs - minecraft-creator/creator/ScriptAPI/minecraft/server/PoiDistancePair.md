---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PoiDistancePair.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PoiDistancePair Interface

Associates a block point-of-interest instance with its squared distance from a query center.

## Properties

### **distance**
`distance: number;`

Squared three-dimensional distance, in blocks squared, from the query center to the POI position.

Type: *number*

### **poi**
`poi: PoiBlockInstance;`

POI instance at this distance.

Type: [*PoiBlockInstance*](PoiBlockInstance.md)
