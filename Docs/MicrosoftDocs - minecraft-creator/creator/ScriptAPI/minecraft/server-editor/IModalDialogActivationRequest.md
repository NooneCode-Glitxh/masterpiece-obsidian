---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IModalDialogActivationRequest.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IModalDialogActivationRequest Interface

Represents modal dialog state for the specific activation request

## Properties

### **id**
`read-only id: string;`

Unique identifier for the request

Type: *string*

### **isValid**
`read-only isValid: boolean;`

Determines if the request is still active

Type: *boolean*

## Methods
- [cancel](#cancel)

### **cancel**
`
cancel(): void
`

Cancels the request if it's still active

**Returns** *void*
