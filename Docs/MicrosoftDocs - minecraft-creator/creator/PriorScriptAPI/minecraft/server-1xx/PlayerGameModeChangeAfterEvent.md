---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerGameModeChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerGameModeChangeAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerGameModeChangeAfterEvent.md).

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
