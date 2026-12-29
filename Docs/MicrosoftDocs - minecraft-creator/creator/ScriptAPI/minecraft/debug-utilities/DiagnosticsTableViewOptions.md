---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DiagnosticsTableViewOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DiagnosticsTableViewOptions Interface

Configuration options for registering a table-based diagnostics view.

## Properties

### **keyLabel**
`keyLabel?: string;`

Optional label for the key column of the table.

Type: *string*

### **showSearchBox**
`showSearchBox?: boolean;`

Whether to show a search box that filters table rows by their key or displayed values using case-insensitive matching. Applies to both Table and MultiColumnTable views. Defaults to false.

Type: *boolean*

### **tableType**
`tableType: DiagnosticsTableDisplayType;`

The display type for the table (e.g. single table or multi-column table).

Type: [*DiagnosticsTableDisplayType*](DiagnosticsTableDisplayType.md)

### **valueLabels**
`valueLabels?: string[];`

Optional array of labels for the value columns of the table.

Type: *string*[]
