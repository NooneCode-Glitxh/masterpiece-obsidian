---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockTypes.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockTypes Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/BlockTypes.md).

Contains a catalog of Minecraft Block Types that are available in this world.

## Methods
- [get](#get)
- [getAll](#getall)

### **get**
`
static get(typeName: string): BlockType | undefined
`

Returns a BlockType object for the specified identifier.

#### **Parameters**
- **typeName**: *string*
  
  Identifier of the block type. Should follow a namespace:id pattern, such as minecraft:dirt.

**Returns** [*BlockType*](BlockType.md) | *undefined* - BlockType object, or undefined if the block type is not available within this world.

### **getAll**
`
static getAll(): BlockType[]
`

Returns a collection of all available block types.

**Returns** [*BlockType*](BlockType.md)[]
