---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ExplosionAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ExplosionAfterEventSignal Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ExplosionAfterEventSignal.md).

Manages callbacks that are connected to when an explosion occurs.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: ExplosionAfterEvent) => void): (arg0: ExplosionAfterEvent) => void
`

Adds a callback that will be called when an explosion occurs.

#### **Parameters**
- **callback**: (arg0: [*ExplosionAfterEvent*](ExplosionAfterEvent.md)) => *void*

**Returns** (arg0: [*ExplosionAfterEvent*](ExplosionAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: ExplosionAfterEvent) => void): void
`

Removes a callback from being called when an explosion occurs.

#### **Parameters**
- **callback**: (arg0: [*ExplosionAfterEvent*](ExplosionAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
