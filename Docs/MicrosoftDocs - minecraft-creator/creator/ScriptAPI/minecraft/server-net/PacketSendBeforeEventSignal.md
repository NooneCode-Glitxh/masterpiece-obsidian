---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/PacketSendBeforeEventSignal.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PacketSendBeforeEventSignal Class

## Methods
- [subscribe](#subscribe)
- [unsubscribe](#unsubscribe)

### **subscribe**
`
subscribe(callback: (arg0: PacketSendBeforeEvent) => void, options?: PacketEventOptions): (arg0: PacketSendBeforeEvent) => void
`

#### **Parameters**
- **callback**: (arg0: [*PacketSendBeforeEvent*](PacketSendBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
- **options**?: [*PacketEventOptions*](PacketEventOptions.md) = `null`

**Returns** (arg0: [*PacketSendBeforeEvent*](PacketSendBeforeEvent.md)) => *void*
  The returned closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.

### **unsubscribe**
`
unsubscribe(callback: (arg0: PacketSendBeforeEvent) => void): void
`

#### **Parameters**
- **callback**: (arg0: [*PacketSendBeforeEvent*](PacketSendBeforeEvent.md)) => *void*
  This closure is called with restricted-execution privilege.
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can be called in early-execution mode.
