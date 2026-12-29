---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerInputModeChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerInputModeChangeAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerInputModeChangeAfterEvent.md).

Event data for when a player input mode changes.

## Properties

### **newInputModeUsed**
`read-only newInputModeUsed: InputMode;`

The new input mode used by the player.

Type: [*InputMode*](InputMode.md)

### **player**
`read-only player: Player;`

The player that had an input mode change.

Type: [*Player*](Player.md)

### **previousInputModeUsed**
`read-only previousInputModeUsed: InputMode;`

The previous input mode used by the player.

Type: [*InputMode*](InputMode.md)
