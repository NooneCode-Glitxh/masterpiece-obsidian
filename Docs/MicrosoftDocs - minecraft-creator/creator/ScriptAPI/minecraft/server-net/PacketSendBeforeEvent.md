---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/PacketSendBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PacketSendBeforeEvent Class

Sent as the server sends a network packet to clients.  If cancelled, the server will not send the network packet to the receiving clients.

## Properties

### **cancel**
`cancel: boolean;`

Type: *boolean*

### **packetId**
`read-only packetId: PacketId;`

The type of network packet.

Type: [*PacketId*](PacketId.md)

### **recipients**
`read-only recipients: (minecraftserver.Player | undefined)[];`

Which clients the network packet is being sent to.

Type: ([*@minecraft/server.Player*](../../../scriptapi/minecraft/server/Player.md) | *undefined*)[]
