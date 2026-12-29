---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntitySkinIdComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntitySkinIdComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntitySkinIdComponent.md).

## Extends
- [*EntityComponent*](EntityComponent.md)

Skin Id value. Can be used to differentiate skins, such as base skins for villagers.

## Properties

### **value**
`value: number;`

Returns the value of the skin Id identifier of the entity.

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

## Constants

### **componentId**
`static read-only componentId = "minecraft:skin_id";`

Type: *string*
