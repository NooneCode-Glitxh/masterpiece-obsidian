---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityTypes.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityTypes Class

Used for accessing all entity types currently available for use within the world.

## Methods
::: moniker range="=minecraft-bedrock-experimental"
- [get](#get)
::: moniker-end
- [getAll](#getall)
::: moniker range="=minecraft-bedrock-stable"
- [get](#get)
::: moniker-end

::: moniker range="=minecraft-bedrock-experimental"
### **get**
`
static get(identifier: EntityIdentifierType<NoInfer<T>>): EntityType | undefined
`

Retrieves an entity type using a string-based identifier.

#### **Parameters**
- **identifier**: *EntityIdentifierType<NoInfer<T>>*

**Returns** *EntityType* | *undefined*

> [!CAUTION]
> This function is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **getAll**
`
static getAll(): EntityType[]
`

Retrieves a set of all entity types within this world.

**Returns** [*EntityType*](EntityType.md)[]

::: moniker range="=minecraft-bedrock-stable"
### **get**
`
static get(identifier: string): EntityType | undefined
`

Retrieves an entity type using a string-based identifier.

#### **Parameters**
- **identifier**: *string*

**Returns** [*EntityType*](EntityType.md) | *undefined*
::: moniker-end
