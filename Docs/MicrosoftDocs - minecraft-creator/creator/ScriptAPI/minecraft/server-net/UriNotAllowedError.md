---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/UriNotAllowedError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# UriNotAllowedError Class

## Extends
- *Error*

An error thrown when a network request targets a URI that is not in the configured allow list.

## Properties

### **uri**
`read-only uri: string;`

URI that was rejected because it is not allowed.

Type: *string*

Notes:
  - This property can be read in early-execution mode.
