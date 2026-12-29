---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/CustomCommandError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CustomCommandError Class

## Extends
- *Error*

Error object thrown when CustomCommandRegistry errors occur.

## Properties

### **reason**
`read-only reason: CustomCommandErrorReason;`

Reason for the error.

Type: [*CustomCommandErrorReason*](CustomCommandErrorReason.md)

Notes:
  - This property can be read in early-execution mode.
