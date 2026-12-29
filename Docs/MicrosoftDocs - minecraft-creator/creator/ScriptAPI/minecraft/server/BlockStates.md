---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockStates.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockStates Class

Enumerates all [*@minecraft/server.BlockStateType*](../../../scriptapi/minecraft/server/BlockStateType.md)s.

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

**Returns** [*BlockStateType*](BlockStateType.md) | *undefined* - Returns the [*@minecraft/server.Block*](../../../scriptapi/minecraft/server/Block.md) state instance if it is found. If the block state instance is not found returns undefined.

### **getAll**
`
static getAll(): BlockStateType[]
`

Retrieves a set of all available block states.

**Returns** [*BlockStateType*](BlockStateType.md)[]
