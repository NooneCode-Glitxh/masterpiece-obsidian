---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/NamespaceNameError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# NamespaceNameError Class (Version 1.x.x)

## Extends
- *Error*

Thrown when a name requires a namespace and an error occurs when validating that namespace

## Properties

### **reason**
`read-only reason: NamespaceNameErrorReason;`

Type: [*NamespaceNameErrorReason*](NamespaceNameErrorReason.md)

Notes:
  - This property can be read in early-execution mode.
