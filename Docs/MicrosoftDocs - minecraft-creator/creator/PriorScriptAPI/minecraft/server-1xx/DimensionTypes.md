---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/DimensionTypes.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DimensionTypes Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/DimensionTypes.md).

Used for accessing all available dimension types. Currently only works with Vanilla dimensions.

## Methods
- [get](#get)
- [getAll](#getall)

### **get**
`
static get(dimensionTypeId: string): DimensionType | undefined
`

Retrieves a dimension type using a string-based identifier. Works with both vanilla dimensions and custom dimensions. Custom dimensions cannot be retrieved until after the system startup event has completed.

#### **Parameters**
- **dimensionTypeId**: *string*

**Returns** [*DimensionType*](DimensionType.md) | *undefined*
  
Notes:
- This function can be called in early-execution mode.

### **getAll**
`
static getAll(): DimensionType[]
`

Retrieves an array of all dimension types. Includes both vanilla dimensions and custom dimensions. Custom dimensions are not included until after the system startup event has completed.

**Returns** [*DimensionType*](DimensionType.md)[]
  
Notes:
- This function can be called in early-execution mode.
