---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockContainerClosedAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockContainerClosedAfterEventSignal Class

Manages callbacks that are connected to when a block container is closed.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: BlockContainerClosedAfterEvent) => void, options?: BlockContainerAccessEventOptions): (arg0: BlockContainerClosedAfterEvent) => void
`

Adds a callback that will be called when a block container is closed.

#### **Parameters**
- **callback**: (arg0: [*BlockContainerClosedAfterEvent*](BlockContainerClosedAfterEvent.md)) => *void*
- **options**?: [*BlockContainerAccessEventOptions*](BlockContainerAccessEventOptions.md) = `null`

**Returns** (arg0: [*BlockContainerClosedAfterEvent*](BlockContainerClosedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: BlockContainerClosedAfterEvent) => void): void
`

Removes a callback from being called when a block container is closed.

#### **Parameters**
- **callback**: (arg0: [*BlockContainerClosedAfterEvent*](BlockContainerClosedAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
