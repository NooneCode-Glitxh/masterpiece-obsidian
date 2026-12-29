---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IRegisterExtensionOptionalParameters.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IRegisterExtensionOptionalParameters Interface

Optional parameter definition for RegisterEditorExtension function Allows the extension registrar to specify optional textual description and notes which would be visible through the extension manager

## Properties

### **description**
`description?: string;`

Description of the extension.

Type: *string*

### **notes**
`notes?: string;`

Additional notes and description of the extension.

Type: *string*

### **toolGroupId**
`toolGroupId?: string;`

An optional custom group identifier that will be used for all Modal Tools created from the registered extension.

Type: *string*
