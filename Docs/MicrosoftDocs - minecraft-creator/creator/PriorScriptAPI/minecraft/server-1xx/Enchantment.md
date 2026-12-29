---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/Enchantment.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Enchantment Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/Enchantment.md).

This interface represents a specific leveled enchantment that is applied to an item.

## Properties

### **level**
`level: number;`

The level of this enchantment instance.

Type: *number*

### **type**
`type: EnchantmentType;`

The enchantment type of this instance.

Type: [*EnchantmentType*](EnchantmentType.md)
