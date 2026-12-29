---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/PlayerLeftError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerLeftError Class

## Extends
- *Error*

Thrown when a form operation fails because the target player has left the game.

## Properties

### **formId**
`read-only formId: string;`

The identifier of the form that was being shown when the player left the game.

Type: *string*

Notes:
  - This property can be read in early-execution mode.
