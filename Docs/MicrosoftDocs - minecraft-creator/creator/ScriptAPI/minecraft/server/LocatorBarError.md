---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/LocatorBarError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LocatorBarError Class

## Extends
- *Error*

Error thrown when a locator bar operation fails. Contains a reason code indicating the specific cause of the error.

## Properties

### **reason**
`read-only reason: LocatorBarErrorReason;`

The [*@minecraft/server.LocatorBarErrorReason*](../../../scriptapi/minecraft/server/LocatorBarErrorReason.md) code that indicates why the locator bar operation failed.

Type: [*LocatorBarErrorReason*](LocatorBarErrorReason.md)

Notes:
  - This property can be read in early-execution mode.
