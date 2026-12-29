---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerButtonInputAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerButtonInputAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerButtonInputAfterEvent.md).

Event data for when a player presses a button.

## Properties

### **button**
`read-only button: InputButton;`

The button this event is about.

Type: [*InputButton*](InputButton.md)

### **newButtonState**
`read-only newButtonState: ButtonState;`

The state that this button transferred to.

Type: [*ButtonState*](ButtonState.md)

### **player**
`read-only player: Player;`

The player that performed the input event.

Type: [*Player*](Player.md)
