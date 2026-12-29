---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerLeaveBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerLeaveBeforeEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerLeaveBeforeEventSignal.md).

Manages callbacks that are connected to a player leaving the world.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PlayerLeaveBeforeEvent) => void): (arg0: PlayerLeaveBeforeEvent) => void
`

Adds a callback that will be called when a player leaves the world.

#### **Parameters**
- **callback**: (arg0: [*PlayerLeaveBeforeEvent*](PlayerLeaveBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.

**Returns** (arg0: [*PlayerLeaveBeforeEvent*](PlayerLeaveBeforeEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PlayerLeaveBeforeEvent) => void): void
`

Removes a callback that will be called when a player leaves the world.

#### **Parameters**
- **callback**: (arg0: [*PlayerLeaveBeforeEvent*](PlayerLeaveBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
