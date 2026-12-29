---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerCursorInventoryComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerCursorInventoryComponent Class

## Extends
- [*EntityComponent*](EntityComponent.md)

Represents the players cursor inventory. Used when moving items between between containers in the inventory UI. Not used with touch controls.

## Properties

### **item**
`read-only item?: ItemStack;`

The ItemStack currently in the players cursor inventory.

Type: [*ItemStack*](ItemStack.md)

Notes:
  - This property can throw errors when used.

## Methods
- [clear](#clear)

### **clear**
`
clear(): void
`

Clears the players cursor inventory.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

## Constants

### **componentId**
`static read-only componentId = "minecraft:cursor_inventory";`

Type: *string*
