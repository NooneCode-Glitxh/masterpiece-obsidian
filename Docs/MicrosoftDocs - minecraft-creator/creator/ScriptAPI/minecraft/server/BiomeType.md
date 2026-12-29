---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BiomeType.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BiomeType Class

Describes a type of biome.

## Properties

### **id**
`read-only id: string;`

Identifier of the biome type.

Type: *string*

## Methods
- [getTags](#gettags)
- [hasTags](#hastags)

### **getTags**
`
getTags(): string[]
`

Returns a list of the biome's tags.

**Returns** *string*[]

### **hasTags**
`
hasTags(tags: string[]): boolean
`

Checks if the biome has all of the provided tags.

#### **Parameters**
- **tags**: *string*[]
  
  The list of tags to check against the biome.

**Returns** *boolean*
