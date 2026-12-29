---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityRidingComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityRidingComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityRidingComponent.md).

## Extends
- [*EntityComponent*](EntityComponent.md)

This component is added to any entity when it is riding another entity.

## Properties

### **entityRidingOn**
`read-only entityRidingOn: Entity;`

The entity this entity is currently riding on.

Type: [*Entity*](Entity.md)

Notes:
  - This property can throw errors when used.

## Constants

### **componentId**
`static read-only componentId = "minecraft:riding";`

Type: *string*
