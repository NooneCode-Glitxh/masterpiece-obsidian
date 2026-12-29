---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/InputEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# InputEventOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/InputEventOptions.md).

An interface that is passed into [*@minecraft/server.PlayerButtonInputAfterEventSignal.subscribe*](../../../priorscriptapi/minecraft/server-1xx/PlayerButtonInputAfterEventSignal.md#subscribe) that filters out which events are passed to the provided callback.

## Properties

### **buttons**
`buttons?: InputButton[];`

The buttons the callback should be called for. If undefined, the callback will be called for all buttons.

Type: [*InputButton*](InputButton.md)[]

### **state**
`state?: ButtonState;`

The state the callback should be called for. If undefined, the callback will be called for all button states.

Type: [*ButtonState*](ButtonState.md)
