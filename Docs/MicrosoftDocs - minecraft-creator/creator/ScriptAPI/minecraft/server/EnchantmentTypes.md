---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EnchantmentTypes.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EnchantmentTypes Class

Contains a catalog of Minecraft Enchantment Types that are available in this world.

## Methods
- [get](#get)
- [getAll](#getall)

### **get**
`
static get(enchantmentId: string): EnchantmentType | undefined
`

Retrieves an enchantment with the specified identifier.

#### **Parameters**
- **enchantmentId**: *string*
  
  Identifier of the enchantment.  For example, "minecraft:flame".

**Returns** [*EnchantmentType*](EnchantmentType.md) | *undefined* - If available, returns an EnchantmentType object that represents the specified enchantment.

### **getAll**
`
static getAll(): EnchantmentType[]
`

Returns a collection of all available enchantment types.

**Returns** [*EnchantmentType*](EnchantmentType.md)[]
