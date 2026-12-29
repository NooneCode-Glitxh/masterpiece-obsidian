---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityMarkVariantComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityMarkVariantComponent Class

## Extends
- [*EntityComponent*](EntityComponent.md)

Additional variant value. Can be used to further differentiate variants.

## Properties

### **value**
`read-only value: number;`

Value of the mark variant value for this entity.

Type: *number*

Notes:
  - This property can throw errors when used.

## Constants

### **componentId**
`static read-only componentId = "minecraft:mark_variant";`

Type: *string*
