---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerInputPermissionCategoryChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerInputPermissionCategoryChangeAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerInputPermissionCategoryChangeAfterEvent.md).

Contains information regarding an event after a players input permissions change.

## Properties

### **category**
`read-only category: InputPermissionCategory;`

The category of input permissions that have changed.

Type: [*InputPermissionCategory*](InputPermissionCategory.md)

### **enabled**
`read-only enabled: boolean;`

The enabled/disabled state of the players input permissions.

Type: *boolean*

### **player**
`read-only player: Player;`

The player that has had their input permissions changed.

Type: [*Player*](Player.md)
