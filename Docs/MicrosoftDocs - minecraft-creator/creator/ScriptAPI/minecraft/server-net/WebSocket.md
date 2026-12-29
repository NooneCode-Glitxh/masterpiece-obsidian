---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/WebSocket.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WebSocket Class

Used to manage WebSocket connections.

## Methods
- [connect](#connect)

### **connect**
`
connect(uri: string, headers?: HttpHeader[]): Promise<WebSocketClient>
`

Attempts to connect a WebSocket client.

#### **Parameters**
- **uri**: *string*
  
  URL to make connection to.
- **headers**?: [*HttpHeader*](HttpHeader.md)[] = `null`

**Returns** Promise&lt;[*WebSocketClient*](WebSocketClient.md)&gt; - An awaitable promise that contains the WebSocket client that was connected.
  
Notes:
- This function can't be called in restricted-execution mode.
