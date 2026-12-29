---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/TLSOnlyError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TLSOnlyError Class

## Extends
- *Error*

An error thrown when secure URI scheme is required but a non-secure URI was provided.

## Properties

### **uri**
`read-only uri: string;`

URI that was rejected for not using secure scheme.

Type: *string*

Notes:
  - This property can be read in early-execution mode.
