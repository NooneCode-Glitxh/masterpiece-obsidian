---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityTypeFamilyComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityTypeFamilyComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityTypeFamilyComponent.md).

## Extends
- [*EntityComponent*](EntityComponent.md)

## Methods
- [getTypeFamilies](#gettypefamilies)
- [hasTypeFamily](#hastypefamily)

### **getTypeFamilies**
`
getTypeFamilies(): string[]
`

**Returns** *string*[]
  
Notes:
- This function can throw errors.

### **hasTypeFamily**
`
hasTypeFamily(typeFamily: string): boolean
`

#### **Parameters**
- **typeFamily**: *string*

**Returns** *boolean*
  
Notes:
- This function can throw errors.

## Constants

### **componentId**
`static read-only componentId = "minecraft:type_family";`

Type: *string*
