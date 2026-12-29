---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EnchantmentType.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EnchantmentType Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EnchantmentType.md).

Contains information on a type of enchantment.

## Properties

### **id**
`read-only id: string;`

The name of the enchantment type.

Type: *string*

### **maxLevel**
`read-only maxLevel: number;`

The maximum level this type of enchantment can have.

Type: *number*

## Methods
- [constructor](#constructor)

### **constructor**
`
new EnchantmentType(enchantmentType: string)
`

#### **Parameters**
- **enchantmentType**: *string*

**Returns** [*EnchantmentType*](EnchantmentType.md)
  
Notes:
- This function can throw errors.
