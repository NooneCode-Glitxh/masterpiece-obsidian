---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/DataDrivenScreenClosedReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DataDrivenScreenClosedReason Enumeration

The reason why a data driven UI screen (MessageBox or CustomForm) was closed.

## Constants
### **ClientClosed**
`ClientClosed = "ClientClosed"`

The screen was closed by the client (e.g., the player dismissed it or there was a client authoritative close button).
### **ServerClosed**
`ServerClosed = "ServerClosed"`

The screen was closed by the server, likely by the close API.
### **UserBusy**
`UserBusy = "UserBusy"`

The screen could not be shown because the player was busy with another UI interaction.
