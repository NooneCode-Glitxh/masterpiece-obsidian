---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-admin/DisconnectedError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DisconnectedError Class

## Extends
- *Error*

An error that is thrown when trying to interact with a join event and the player is disconnected.

## Properties

### **id**
`read-only id: string;`

The id of the player that was disconnected.

Type: *string*

Notes:
  - This property can be read in early-execution mode.
