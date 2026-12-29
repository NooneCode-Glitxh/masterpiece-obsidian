---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntitySkinIdComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntitySkinIdComponent Class

## Extends
- [*EntityComponent*](EntityComponent.md)

Skin Id value. Can be used to differentiate skins, such as base skins for villagers.

## Properties

### **value**
`read-only value: number;`

Returns the value of the skin Id identifier of the entity.

Type: *number*

Notes:
  - This property can throw errors when used.

## Constants

### **componentId**
`static read-only componentId = "minecraft:skin_id";`

Type: *string*
