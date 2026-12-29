---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerInputModeChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerInputModeChangeAfterEvent Class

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
