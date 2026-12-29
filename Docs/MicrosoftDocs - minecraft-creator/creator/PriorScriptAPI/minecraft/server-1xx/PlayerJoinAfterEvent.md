---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerJoinAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerJoinAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerJoinAfterEvent.md).

Contains information regarding a player that has joined.  See the playerSpawn event for more detailed information that could be returned after the first time a player has spawned within the game.

## Properties

### **playerId**
`read-only playerId: string;`

Opaque string identifier of the player that joined the game.

Type: *string*

### **playerName**
`read-only playerName: string;`

Name of the player that has joined.

Type: *string*
