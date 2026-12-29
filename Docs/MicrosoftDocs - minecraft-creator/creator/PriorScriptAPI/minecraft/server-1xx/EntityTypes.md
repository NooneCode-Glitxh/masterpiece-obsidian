---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityTypes.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityTypes Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityTypes.md).

Used for accessing all entity types currently available for use within the world.

## Methods
- [get](#get)
- [getAll](#getall)

### **get**
`
static get(identifier: string): EntityType | undefined
`

Retrieves an entity type using a string-based identifier.

#### **Parameters**
- **identifier**: *string*

**Returns** [*EntityType*](EntityType.md) | *undefined*

### **getAll**
`
static getAll(): EntityType[]
`

Retrieves a set of all entity types within this world.

**Returns** [*EntityType*](EntityType.md)[]
