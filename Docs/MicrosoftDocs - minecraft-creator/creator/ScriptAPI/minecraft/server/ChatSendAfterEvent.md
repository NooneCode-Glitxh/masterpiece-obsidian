---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ChatSendAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ChatSendAfterEvent Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

An event that fires as players enter chat messages.

## Properties

### **message**
`read-only message: string;`

Message that is being broadcast.

Type: *string*

### **sender**
`read-only sender: Player;`

Player that sent the chat message.

Type: [*Player*](Player.md)

### **targets**
`read-only targets?: Player[];`

Optional list of players that will receive this message. If defined, this message is directly targeted to one or more players (i.e., is not broadcast.)

Type: [*Player*](Player.md)[]
