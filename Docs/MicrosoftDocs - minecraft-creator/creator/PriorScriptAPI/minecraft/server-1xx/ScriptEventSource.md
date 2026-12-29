---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ScriptEventSource.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ScriptEventSource Enumeration (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ScriptEventSource.md).

Describes where the script event originated from.

## Constants
### **Block**
`Block = "Block"`

The script event originated from a Block such as a Command Block.
### **Entity**
`Entity = "Entity"`

The script event originated from an Entity such as a Player, Command Block Minecart or Animation Controller.
### **NPCDialogue**
`NPCDialogue = "NPCDialogue"`

The script event originated from an NPC dialogue.
### **Server**
`Server = "Server"`

The script event originated from the server, such as from a runCommand API call or a dedicated server console.
