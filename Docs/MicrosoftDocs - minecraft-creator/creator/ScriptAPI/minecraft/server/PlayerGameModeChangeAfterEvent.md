---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerGameModeChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerGameModeChangeAfterEvent Class

Contains information regarding an event after a players game mode is changed.

## Properties

### **fromGameMode**
`read-only fromGameMode: GameMode;`

The previous game mode before the change.

Type: [*GameMode*](GameMode.md)

### **player**
`read-only player: Player;`

Source Player for this event.

Type: [*Player*](Player.md)

### **toGameMode**
`read-only toGameMode: GameMode;`

The current game mode after the change.

Type: [*GameMode*](GameMode.md)
