---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/ObservableOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ObservableOptions Interface

Configuration options for creating an Observable. Controls how the observable value can be accessed and modified.

## Properties

### **clientWritable**
`clientWritable: boolean;`

When true, allows the client to write to this observable's value directly, enabling two-way data binding between the UI and the observable.

Type: *boolean*
