---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ChatSendBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ChatSendBeforeEvent Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

An event that fires as players enter chat messages.

## Properties

### **cancel**
`cancel: boolean;`

If set to true in a beforeChat event handler, this message is not broadcast out.

Type: *boolean*

### **message**
`read-only message: string;`

Message that is being broadcast.

Type: *string*

### **sender**
`read-only sender: Player;`

Player that sent the chat message.

Type: [*Player*](Player.md)

### **targets**
`targets?: Player[];`

Optional list of players that will receive this message. If defined, this message is directly targeted to one or more players (i.e., is not broadcast). This list can be modified to change the message recipients.

Type: [*Player*](Player.md)[]
