---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerSwingStartAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerSwingStartAfterEventSignal Class

Manages callbacks that are connected to when a player starts to swing their arm (e.g. attacking, using an item, interacting).

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerSwingStartAfterEvent) => void, options?: PlayerSwingEventOptions): (arg0: PlayerSwingStartAfterEvent) => void
`

Adds a callback that will be called when a player starts to swing their arm (e.g. attacking, using an item, interacting).

#### **Parameters**
- **callback**: (arg0: [*PlayerSwingStartAfterEvent*](PlayerSwingStartAfterEvent.md)) => *void*
- **options**?: [*PlayerSwingEventOptions*](PlayerSwingEventOptions.md) = `null`

**Returns** (arg0: [*PlayerSwingStartAfterEvent*](PlayerSwingStartAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerSwingStartAfterEvent) => void): void
`

Removes a callback from being called when a player starts to swing their arm (e.g. attacking, using an item, interacting).

#### **Parameters**
- **callback**: (arg0: [*PlayerSwingStartAfterEvent*](PlayerSwingStartAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
