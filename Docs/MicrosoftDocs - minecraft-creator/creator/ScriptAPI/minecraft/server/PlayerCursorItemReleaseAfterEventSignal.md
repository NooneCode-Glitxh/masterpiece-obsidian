---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerCursorItemReleaseAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerCursorItemReleaseAfterEventSignal Class

Manages callbacks for items released from a player's cursor to a container.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerCursorItemReleaseAfterEvent) => void): (arg0: PlayerCursorItemReleaseAfterEvent) => void
`

Adds a callback that is called when a player releases an item from their cursor to a container.

#### **Parameters**
- **callback**: (arg0: [*PlayerCursorItemReleaseAfterEvent*](PlayerCursorItemReleaseAfterEvent.md)) => *void*
  
  The callback function invoked when the event fires.

**Returns** (arg0: [*PlayerCursorItemReleaseAfterEvent*](PlayerCursorItemReleaseAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerCursorItemReleaseAfterEvent) => void): void
`

Removes a previously registered event callback.

#### **Parameters**
- **callback**: (arg0: [*PlayerCursorItemReleaseAfterEvent*](PlayerCursorItemReleaseAfterEvent.md)) => *void*
  
  The callback function to remove.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
