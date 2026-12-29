---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerUseNameTagAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerUseNameTagAfterEventSignal Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

Manages callbacks that are connected to when a player successfully names an Entity with a named Name Tag item.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerUseNameTagAfterEvent) => void): (arg0: PlayerUseNameTagAfterEvent) => void
`

Subscribes the specified callback to a player use name tag after event.

#### **Parameters**
- **callback**: (arg0: [*PlayerUseNameTagAfterEvent*](PlayerUseNameTagAfterEvent.md)) => *void*

**Returns** (arg0: [*PlayerUseNameTagAfterEvent*](PlayerUseNameTagAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerUseNameTagAfterEvent) => void): void
`

Removes the specified callback from a player use name tag after event.

#### **Parameters**
- **callback**: (arg0: [*PlayerUseNameTagAfterEvent*](PlayerUseNameTagAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
