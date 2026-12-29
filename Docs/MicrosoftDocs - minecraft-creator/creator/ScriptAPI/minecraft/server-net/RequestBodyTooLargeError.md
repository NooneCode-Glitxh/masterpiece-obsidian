---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/RequestBodyTooLargeError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# RequestBodyTooLargeError Class

## Extends
- *Error*

An error thrown when an network request body exceeds the configured size limit.

## Properties

### **maxBytes**
`read-only maxBytes: number;`

Configured maximum body size in bytes.

Type: *number*

Notes:
  - This property can be read in early-execution mode.

### **providedBytes**
`read-only providedBytes: number;`

Request body size in bytes.

Type: *number*

Notes:
  - This property can be read in early-execution mode.
