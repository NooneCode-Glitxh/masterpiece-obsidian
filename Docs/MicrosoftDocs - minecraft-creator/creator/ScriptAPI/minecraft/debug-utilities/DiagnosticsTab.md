---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DiagnosticsTab.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DiagnosticsTab Class

Represents a tab that is displayed in the live diagnostics panel of the debugger. It can contain various data including 'DiagnosticsViews' which are used to display live stats data in the form of graphs or tables.

## Properties

### **tabName**
`read-only tabName: string;`

The name of the tab. This determines the name shown in the live diagnostics section of the Minecraft VS Code debugger extension list.

Type: *string*

### **views**
`read-only views: DiagnosticsView[];`

The list of views currently associated and displayed in this tab.

Type: [*DiagnosticsView*](DiagnosticsView.md)[]

## Methods
- [addView](#addview)
- [containsView](#containsview)
- [removeView](#removeview)

### **addView**
`
addView(view: DiagnosticsView): void
`

Registers an existing diagnostics view under the given tab for display in the live diagnostics.

#### **Parameters**
- **view**: [*DiagnosticsView*](DiagnosticsView.md)
  
  The existing view to add to this tab.

### **containsView**
`
containsView(view: DiagnosticsView): boolean
`

Returns whether the given view is currently registered and used by this tab.

#### **Parameters**
- **view**: [*DiagnosticsView*](DiagnosticsView.md)

**Returns** *boolean*

### **removeView**
`
removeView(view: DiagnosticsView): void
`

Removes a diagnostics view from this tab. It will no longer be rendered.

#### **Parameters**
- **view**: [*DiagnosticsView*](DiagnosticsView.md)
  
  The DiagnosticsView instance to remove.
