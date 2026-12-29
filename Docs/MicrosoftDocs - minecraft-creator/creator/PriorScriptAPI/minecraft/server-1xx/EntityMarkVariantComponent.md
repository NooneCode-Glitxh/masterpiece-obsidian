---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityMarkVariantComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityMarkVariantComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityMarkVariantComponent.md).

## Extends
- [*EntityComponent*](EntityComponent.md)

Additional variant value. Can be used to further differentiate variants.

## Properties

### **value**
`value: number;`

Value of the mark variant value for this entity.

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

## Constants

### **componentId**
`static read-only componentId = "minecraft:mark_variant";`

Type: *string*
