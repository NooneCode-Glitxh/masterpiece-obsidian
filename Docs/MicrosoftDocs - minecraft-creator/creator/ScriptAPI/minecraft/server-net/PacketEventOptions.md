---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/PacketEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PacketEventOptions Interface

Options for events triggered by network packets.

## Properties

### **ignoredPacketIds**
`ignoredPacketIds?: PacketId[];`

If provided, packet IDs in this list will not trigger the event subscriptions.

Type: [*PacketId*](PacketId.md)[]

### **monitoredPacketIds**
`monitoredPacketIds?: PacketId[];`

If provided only packet IDs in this list will trigger the event subscriptions.

Type: [*PacketId*](PacketId.md)[]
