---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerInputPermissionCategoryChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerInputPermissionCategoryChangeAfterEvent Class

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
