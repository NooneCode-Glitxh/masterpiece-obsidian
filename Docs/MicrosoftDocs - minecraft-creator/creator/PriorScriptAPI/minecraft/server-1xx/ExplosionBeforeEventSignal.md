---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ExplosionBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ExplosionBeforeEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ExplosionBeforeEventSignal.md).

Manages callbacks that are connected to before an explosion occurs.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ExplosionBeforeEvent) => void): (arg0: ExplosionBeforeEvent) => void
`

Adds a callback that will be called when before an explosion occurs. The callback can optionally change or cancel explosion behavior.

#### **Parameters**
- **callback**: (arg0: [*ExplosionBeforeEvent*](ExplosionBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.

**Returns** (arg0: [*ExplosionBeforeEvent*](ExplosionBeforeEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ExplosionBeforeEvent) => void): void
`

Removes a callback from being called from before when an explosion would occur.

#### **Parameters**
- **callback**: (arg0: [*ExplosionBeforeEvent*](ExplosionBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
