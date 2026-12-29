---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityEnderInventoryComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityEnderInventoryComponent Class

## Extends
- [*EntityComponent*](EntityComponent.md)

Represents this entity's ender inventory properties. This component is always present on players and any items in its container will display for the player when they access an ender chest.

## Properties

### **container**
`read-only container: Container;`

Defines the ender inventory container for this entity. The container will be undefined if the entity has been removed.

Type: [*Container*](Container.md)

Notes:
  - This property can throw errors when used.
    - Throws [*InvalidEntityError*](InvalidEntityError.md)

## Constants

### **componentId**
`static read-only componentId = "minecraft:ender_inventory";`

Type: *string*
