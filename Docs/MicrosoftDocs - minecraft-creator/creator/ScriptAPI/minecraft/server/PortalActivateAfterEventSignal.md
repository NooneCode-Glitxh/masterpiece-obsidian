---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PortalActivateAfterEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PortalActivateAfterEventSignal Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PortalActivateAfterEvent) => void): (arg0: PortalActivateAfterEvent) => void
`

#### **Parameters**
- **callback**: (arg0: [*PortalActivateAfterEvent*](PortalActivateAfterEvent.md)) => *void*

**Returns** (arg0: [*PortalActivateAfterEvent*](PortalActivateAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PortalActivateAfterEvent) => void): void
`

#### **Parameters**
- **callback**: (arg0: [*PortalActivateAfterEvent*](PortalActivateAfterEvent.md)) => *void*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
