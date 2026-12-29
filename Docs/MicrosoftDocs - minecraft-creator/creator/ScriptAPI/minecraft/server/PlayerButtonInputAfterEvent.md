---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerButtonInputAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerButtonInputAfterEvent Class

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
