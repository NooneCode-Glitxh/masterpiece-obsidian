---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityIsTamedComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityIsTamedComponent Class

## Extends
- [*EntityComponent*](EntityComponent.md)

When added, this component signifies that this entity is currently tamed.

## Properties

### **tamedToPlayer**
`read-only tamedToPlayer?: Player;`

Returns the player that has tamed the entity, or 'undefined' if the entity has no player owner.

Type: [*Player*](Player.md)

Notes:
  - This property can throw errors when used.
    - Throws [*InvalidEntityError*](InvalidEntityError.md)

### **tamedToPlayerId**
`read-only tamedToPlayerId?: string;`

Returns the id of the player that has tamed the entity, or 'undefined' if the entity has no player owner.

Type: *string*

Notes:
  - This property can throw errors when used.
    - Throws [*InvalidEntityError*](InvalidEntityError.md)

## Constants

### **componentId**
`static read-only componentId = "minecraft:is_tamed";`

Type: *string*
