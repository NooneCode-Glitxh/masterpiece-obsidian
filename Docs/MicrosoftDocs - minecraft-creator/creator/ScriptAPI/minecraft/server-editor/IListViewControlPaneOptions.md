---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IListViewControlPaneOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IListViewControlPaneOptions Interface

## Properties

### **actions**
`actions?: ListViewControlAction[];`

Default actions

Type: *ListViewControlAction*[]

### **filterTooltip**
`filterTooltip?: LocalizedString;`

Localization key for the tooltip displayed when hovering the filter icon. Leave undefined or empty to suppress the tooltip.

Type: *LocalizedString*

### **onActionClicked**
`onActionClicked?: (arg0: string) => void;`

This function will be called whenever user clicks an action

Type: (arg0: *string*) => *void*

### **visible**
`visible?: boolean;`

Initial visibility state. It undefined, it will be false.

Type: *boolean*
