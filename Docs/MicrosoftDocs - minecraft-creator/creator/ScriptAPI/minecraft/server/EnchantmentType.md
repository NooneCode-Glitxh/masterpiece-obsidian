---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EnchantmentType.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EnchantmentType Class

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
