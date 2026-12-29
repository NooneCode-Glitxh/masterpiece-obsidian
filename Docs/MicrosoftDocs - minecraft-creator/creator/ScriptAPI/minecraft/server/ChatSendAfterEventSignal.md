---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ChatSendAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ChatSendAfterEventSignal Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

Manages callbacks that are connected to chat messages being sent.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ChatSendAfterEvent) => void): (arg0: ChatSendAfterEvent) => void
`

Adds a callback that will be called when new chat messages are sent.

#### **Parameters**
- **callback**: (arg0: [*ChatSendAfterEvent*](ChatSendAfterEvent.md)) => *void*

**Returns** (arg0: [*ChatSendAfterEvent*](ChatSendAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ChatSendAfterEvent) => void): void
`

Removes a callback from being called when new chat messages are sent.

#### **Parameters**
- **callback**: (arg0: [*ChatSendAfterEvent*](ChatSendAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
