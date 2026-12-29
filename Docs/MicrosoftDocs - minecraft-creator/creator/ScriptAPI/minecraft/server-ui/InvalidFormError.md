---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/InvalidFormError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# InvalidFormError Class

## Extends
- *Error*

Thrown when attempting to interact with a form using an invalid or unknown form identifier.

## Properties

### **formId**
`read-only formId: string;`

The identifier of the invalid form that was referenced.

Type: *string*

Notes:
  - This property can be read in early-execution mode.
