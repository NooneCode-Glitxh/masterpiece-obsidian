---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/FormVisibilityError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# FormVisibilityError Class

## Extends
- *Error*

Thrown when a form visibility operation fails, such as attempting to show a form that is already showing or attempting to close a form that is not currently open.

## Properties

### **formId**
`read-only formId: string;`

The identifier of the form that caused the visibility error.

Type: *string*

Notes:
  - This property can be read in early-execution mode.

### **reason**
`read-only reason: FormVisibilityErrorReason;`

The reason the form visibility operation failed.

Type: [*FormVisibilityErrorReason*](FormVisibilityErrorReason.md)

Notes:
  - This property can be read in early-execution mode.
