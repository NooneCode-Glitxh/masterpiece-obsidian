---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerUseNameTagAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerUseNameTagAfterEvent Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

Contains information related to when a player successfully names an Entity with a named Name Tag item.

## Properties

### **entityNamed**
`entityNamed: Entity;`

The entity that was named by the player.

Type: [*Entity*](Entity.md)

Notes:
  - This property can't be edited in restricted-execution mode.

### **newName**
`newName: string;`

The new name that the player has given to the entity.

Type: *string*

Notes:
  - This property can't be edited in restricted-execution mode.

### **player**
`player: Player;`

Handle to the player that used the name tag.

Type: [*Player*](Player.md)

Notes:
  - This property can't be edited in restricted-execution mode.

### **previousName**
`previousName?: string;`

The previous name of the entity before the player used the name tag. This will be undefined if the entity was not previously named.

Type: *string*

Notes:
  - This property can't be edited in restricted-execution mode.
