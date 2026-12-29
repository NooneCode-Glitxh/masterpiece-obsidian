---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-ui-1xx/FormRejectError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# FormRejectError Class (Version 1.x.x)

## Extends
- *Error*

Thrown when a form is rejected. Contains the reason for the rejection.

## Properties

### **reason**
`read-only reason: FormRejectReason;`

The reason the form was rejected.

Type: [*FormRejectReason*](FormRejectReason.md)

Notes:
  - This property can be read in early-execution mode.
