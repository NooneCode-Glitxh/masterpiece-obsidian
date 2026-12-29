---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/InvalidFormModificationError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# InvalidFormModificationError Class

## Extends
- *Error*

Thrown when attempting to modify a form after it has already been shown to a player. Form properties cannot be changed while the form is active.

## Properties

### **formId**
`read-only formId: string;`

The identifier of the form that was illegally modified after being shown.

Type: *string*

Notes:
  - This property can be read in early-execution mode.
