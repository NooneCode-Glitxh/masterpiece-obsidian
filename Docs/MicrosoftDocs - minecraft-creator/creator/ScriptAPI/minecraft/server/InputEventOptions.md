---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/InputEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# InputEventOptions Interface

An interface that is passed into [*@minecraft/server.PlayerButtonInputAfterEventSignal.subscribe*](../../../scriptapi/minecraft/server/PlayerButtonInputAfterEventSignal.md#subscribe) that filters out which events are passed to the provided callback.

## Properties

### **buttons**
`buttons?: InputButton[];`

The buttons the callback should be called for. If undefined, the callback will be called for all buttons.

Type: [*InputButton*](InputButton.md)[]

### **state**
`state?: ButtonState;`

The state the callback should be called for. If undefined, the callback will be called for all button states.

Type: [*ButtonState*](ButtonState.md)
