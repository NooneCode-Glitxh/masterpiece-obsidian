---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerGameModeChangeBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerGameModeChangeBeforeEvent Class

Contains information regarding an event before a player interacts with an entity.

## Properties

### **cancel**
`cancel: boolean;`

If set to true the game mode change will be cancelled.

Type: *boolean*

### **fromGameMode**
`read-only fromGameMode: GameMode;`

The current game mode.

Type: [*GameMode*](GameMode.md)

### **player**
`read-only player: Player;`

Source Player for this event.

Type: [*Player*](Player.md)

### **toGameMode**
`toGameMode: GameMode;`

The game mode being changed to.

Type: [*GameMode*](GameMode.md)
