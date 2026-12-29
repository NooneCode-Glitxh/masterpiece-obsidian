---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerSpawnAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerSpawnAfterEventSignal Class

Registers an event when a player is spawned (or re-spawned after death) and fully ready within the world.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerSpawnAfterEvent) => void): (arg0: PlayerSpawnAfterEvent) => void
`

Registers a new event receiver for this particular type of event.

#### **Parameters**
- **callback**: (arg0: [*PlayerSpawnAfterEvent*](PlayerSpawnAfterEvent.md)) => *void*

**Returns** (arg0: [*PlayerSpawnAfterEvent*](PlayerSpawnAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerSpawnAfterEvent) => void): void
`

De-registers an event receiver for the player spawn event.

#### **Parameters**
- **callback**: (arg0: [*PlayerSpawnAfterEvent*](PlayerSpawnAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
