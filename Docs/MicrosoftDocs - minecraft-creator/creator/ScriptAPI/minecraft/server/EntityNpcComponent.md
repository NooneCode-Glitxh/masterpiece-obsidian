---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityNpcComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityNpcComponent Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

## Extends
- [*EntityComponent*](EntityComponent.md)

Adds NPC capabilities to an entity such as custom skin, name, and dialogue interactions.

## Properties

### **defaultScene**
`defaultScene: string;`

The DialogueScene that is opened when players first interact with the NPC.

Type: *string*

Notes:
  - This property can't be edited in restricted-execution mode.

### **name**
`name: string;`

The name of the NPC as it is displayed to players.

Type: *string*

Notes:
  - This property can't be edited in restricted-execution mode.

### **skinIndex**
`skinIndex: number;`

The index of the skin the NPC will use.

Type: *number*

Notes:
  - This property can't be edited in restricted-execution mode.

## Constants

### **componentId**
`static read-only componentId = "minecraft:npc";`

Type: *string*
