---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ItemInventoryComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemInventoryComponent Class

## Extends
- [*ItemComponent*](ItemComponent.md)

This component is added to items with the `Storage Item` component. Can access and modify this items inventory container.

## Properties

### **container**
`read-only container: Container;`

Type: [*Container*](Container.md)

Notes:
  - This property can throw errors when used.
    - Throws [*InvalidContainerError*](InvalidContainerError.md)

## Constants

### **componentId**
`static read-only componentId = "minecraft:inventory";`

Type: *string*
