---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DiagnosticsTableDisplayType.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DiagnosticsTableDisplayType Enumeration

The display type for the table (e.g. single table or multi-column table).

## Constants
### **Table**
`Table = 0`

A simple table of keys to values (2 columns). Does not track history or value changes.
### **MultiColumnTable**
`MultiColumnTable = 1`

A table of keys to multiple values. The amount of value columns is driven by the data. Does not track history or value changes.
