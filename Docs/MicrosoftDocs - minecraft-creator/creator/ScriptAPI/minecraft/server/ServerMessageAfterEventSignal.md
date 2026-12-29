---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ServerMessageAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ServerMessageAfterEventSignal Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

Manages callbacks that are message passing to a server. This event is not currently fully implemented, and should not be used.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: MessageReceiveAfterEvent) => void): (arg0: MessageReceiveAfterEvent) => void
`

Adds a callback that will be called when an internal message is passed.

#### **Parameters**
- **callback**: (arg0: [*MessageReceiveAfterEvent*](MessageReceiveAfterEvent.md)) => *void*

**Returns** (arg0: [*MessageReceiveAfterEvent*](MessageReceiveAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: MessageReceiveAfterEvent) => void): void
`

Removes a callback from being called when an internal message is passed.

#### **Parameters**
- **callback**: (arg0: [*MessageReceiveAfterEvent*](MessageReceiveAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
