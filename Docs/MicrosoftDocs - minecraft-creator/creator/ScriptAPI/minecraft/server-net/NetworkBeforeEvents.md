---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/NetworkBeforeEvents.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# NetworkBeforeEvents Class

## Properties

### **packetReceive**
`read-only packetReceive: PacketReceiveBeforeEventSignal;`

Type: [*PacketReceiveBeforeEventSignal*](PacketReceiveBeforeEventSignal.md)

Notes:
  - This property can be read in early-execution mode.

### **packetSend**
`read-only packetSend: PacketSendBeforeEventSignal;`

Type: [*PacketSendBeforeEventSignal*](PacketSendBeforeEventSignal.md)

Notes:
  - This property can be read in early-execution mode.
