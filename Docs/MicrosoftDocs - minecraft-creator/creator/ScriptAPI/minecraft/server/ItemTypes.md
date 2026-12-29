---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ItemTypes.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemTypes Class

Returns the set of item types registered within Minecraft.

## Methods
- [get](#get)
- [getAll](#getall)

### **get**
`
static get(itemId: string): ItemType | undefined
`

Returns a specific item type, if available within Minecraft.

#### **Parameters**
- **itemId**: *string*

**Returns** [*ItemType*](ItemType.md) | *undefined*

### **getAll**
`
static getAll(): ItemType[]
`

Retrieves all available item types registered within Minecraft.

**Returns** [*ItemType*](ItemType.md)[]
