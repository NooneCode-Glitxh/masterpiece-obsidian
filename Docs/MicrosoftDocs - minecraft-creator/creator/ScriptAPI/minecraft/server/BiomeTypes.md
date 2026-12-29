---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BiomeTypes.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BiomeTypes Class

Supports a catalog of available biome types registered within Minecraft.

## Methods
- [get](#get)
- [getAll](#getall)

### **get**
`
static get(typeName: string): BiomeType | undefined
`

Returns a specific biome type.

#### **Parameters**
- **typeName**: *string*
  
  Identifier of the biome.  Generally, namespaced identifiers (e.g., minecraft:frozen_peaks) should be used.

**Returns** [*BiomeType*](BiomeType.md) | *undefined* - If the biome exists, a BiomeType object is returned. If not, undefined is returned.

### **getAll**
`
static getAll(): BiomeType[]
`

Returns all registered biome types within Minecraft

**Returns** [*BiomeType*](BiomeType.md)[]
