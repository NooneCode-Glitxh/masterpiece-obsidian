---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PrimitiveShapeQueryOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PrimitiveShapeQueryOptions Interface

Contains optional filters that control which primitive shapes are returned from a primitive shapes query.

## Properties

### **attachedTo**
`attachedTo?: Entity;`

If specified, only returns shapes attached to this entity.

Type: [*Entity*](Entity.md)

### **location**
`location?: Vector3;`

Adds a seed location to the query that is used in conjunction with distance properties.

Type: [*Vector3*](Vector3.md)

### **maxDistance**
`maxDistance?: number;`

If specified, only includes shapes that are less than this distance away from the location specified in the location property.

Type: *number*

### **minDistance**
`minDistance?: number;`

If specified, only includes shapes that are at least this distance away from the location specified in the location property.

Type: *number*
