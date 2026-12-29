---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockStateType.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockStateType Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/BlockStateType.md).

Represents a configurable state value of a block instance.  For example, the facing direction of stairs is accessible as a block state. 

## Properties

### **id**
`read-only id: string;`

Identifier of the block property.

Type: *string*

### **validValues**
`read-only validValues: (boolean | number | string)[];`

A set of valid values for the block property.

Type: (*boolean* | *number* | *string*)[]
