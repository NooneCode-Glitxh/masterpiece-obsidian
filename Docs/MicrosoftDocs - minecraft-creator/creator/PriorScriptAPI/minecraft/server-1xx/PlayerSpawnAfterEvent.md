---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerSpawnAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerSpawnAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerSpawnAfterEvent.md).

An event that contains more information about a player spawning.

## Properties

### **initialSpawn**
`initialSpawn: boolean;`

If true, this is the initial spawn of a player after joining the game.

Type: *boolean*

Notes:
  - This property can't be edited in restricted-execution mode.

### **player**
`player: Player;`

Object that represents the player that joined the game.

Type: [*Player*](Player.md)

Notes:
  - This property can't be edited in restricted-execution mode.
