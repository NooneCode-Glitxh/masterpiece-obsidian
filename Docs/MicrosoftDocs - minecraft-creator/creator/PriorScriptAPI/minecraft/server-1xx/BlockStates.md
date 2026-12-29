---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockStates.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockStates Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/BlockStates.md).

Enumerates all [*@minecraft/server.BlockStateType*](../../../priorscriptapi/minecraft/server-1xx/BlockStateType.md)s.

## Methods
- [get](#get)
- [getAll](#getall)

### **get**
`
static get(stateName: string): BlockStateType | undefined
`

Retrieves a specific block state instance.

#### **Parameters**
- **stateName**: *string*

**Returns** [*BlockStateType*](BlockStateType.md) | *undefined* - Returns the [*@minecraft/server.Block*](../../../priorscriptapi/minecraft/server-1xx/Block.md) state instance if it is found. If the block state instance is not found returns undefined.

### **getAll**
`
static getAll(): BlockStateType[]
`

Retrieves a set of all available block states.

**Returns** [*BlockStateType*](BlockStateType.md)[]
