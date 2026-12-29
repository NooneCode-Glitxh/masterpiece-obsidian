---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/PacketReceiveBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PacketReceiveBeforeEventSignal Class

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PacketReceivedBeforeEvent) => void, options?: PacketEventOptions): (arg0: PacketReceivedBeforeEvent) => void
`

#### **Parameters**
- **callback**: (arg0: [*PacketReceivedBeforeEvent*](PacketReceivedBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
- **options**?: [*PacketEventOptions*](PacketEventOptions.md) = `null`

**Returns** (arg0: [*PacketReceivedBeforeEvent*](PacketReceivedBeforeEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PacketReceivedBeforeEvent) => void): void
`

#### **Parameters**
- **callback**: (arg0: [*PacketReceivedBeforeEvent*](PacketReceivedBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
