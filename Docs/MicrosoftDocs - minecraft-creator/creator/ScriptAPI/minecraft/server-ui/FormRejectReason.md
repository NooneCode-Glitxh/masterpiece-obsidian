---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/FormRejectReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# FormRejectReason Enumeration

An enum representing the reasons why a form was rejected.

## Constants
### **MalformedResponse**
`MalformedResponse = "MalformedResponse"`

The form was rejected because the response from the client was malformed or could not be parsed.
### **PlayerQuit**
`PlayerQuit = "PlayerQuit"`

The form was rejected because the player quit the game before responding.
### **ServerShutdown**
`ServerShutdown = "ServerShutdown"`

The form was rejected because the server shut down before the player responded.
