---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ChunkUnloadAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ChunkUnloadAfterEventSignal Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

Manages subscriptions to the server chunk unload after-event.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ChunkUnloadAfterEvent) => void): (arg0: ChunkUnloadAfterEvent) => void
`

Adds a callback that is called when a server-generated chunk is no longer loaded or stops ticking. These events share the same chunk lifetime as [*@minecraft/server.Dimension.isChunkLoaded*](../../../scriptapi/minecraft/server/Dimension.md#ischunkloaded).

#### **Parameters**
- **callback**: (arg0: [*ChunkUnloadAfterEvent*](ChunkUnloadAfterEvent.md)) => *void*

**Returns** (arg0: [*ChunkUnloadAfterEvent*](ChunkUnloadAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ChunkUnloadAfterEvent) => void): void
`

Removes a previously registered chunk unload callback.

#### **Parameters**
- **callback**: (arg0: [*ChunkUnloadAfterEvent*](ChunkUnloadAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
