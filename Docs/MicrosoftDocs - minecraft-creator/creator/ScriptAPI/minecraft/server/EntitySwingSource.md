---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntitySwingSource.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntitySwingSource Enumeration

Enumerator describing the source of an Entity swing. Sent as part of [*@minecraft/server.PlayerSwingStartAfterEvent*](../../../scriptapi/minecraft/server/PlayerSwingStartAfterEvent.md)

## Constants
### **Attack**
`Attack = "Attack"`

Sent when the Entity swings as part of an attack.
### **Build**
`Build = "Build"`

Sent when the Entity swings as part of a build action.
### **DropItem**
`DropItem = "DropItem"`

Sent when the Entity swings as part of dropping an item.
### **Event**
`Event = "Event"`

Sent when the Entity swings as part of an event response.
### **Interact**
`Interact = "Interact"`

Sent when the Entity swings as part of an interaction.
### **Mine**
`Mine = "Mine"`

Sent when the Entity swings as part of a mine action.
### **None**
`None = "None"`

Sent when the Entity swing has no determinable source.
### **ThrowItem**
`ThrowItem = "ThrowItem"`

Sent when the Entity swings as part of throwing an item.
### **UseItem**
`UseItem = "UseItem"`

Sent when the Entity swings as part of using an item.
