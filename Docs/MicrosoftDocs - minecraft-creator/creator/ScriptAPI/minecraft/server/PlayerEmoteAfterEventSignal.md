---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerEmoteAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerEmoteAfterEventSignal Class

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerEmoteAfterEvent) => void): (arg0: PlayerEmoteAfterEvent) => void
`

#### **Parameters**
- **callback**: (arg0: [*PlayerEmoteAfterEvent*](PlayerEmoteAfterEvent.md)) => *void*

**Returns** (arg0: [*PlayerEmoteAfterEvent*](PlayerEmoteAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerEmoteAfterEvent) => void): void
`

#### **Parameters**
- **callback**: (arg0: [*PlayerEmoteAfterEvent*](PlayerEmoteAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
