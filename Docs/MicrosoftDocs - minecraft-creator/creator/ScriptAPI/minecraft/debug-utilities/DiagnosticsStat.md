---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DiagnosticsStat.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DiagnosticsStat Interface

Represents a single stat entry with a name and optional values to be pushed to a DiagnosticsView.

## Properties

### **name**
`name: string;`

The name identifier for this stat entry.

Type: *string*

### **values**
`values?: (number | string)[];`

Optional array of numeric or string values associated with this stat entry.

Type: (*number* | *string*)[]
