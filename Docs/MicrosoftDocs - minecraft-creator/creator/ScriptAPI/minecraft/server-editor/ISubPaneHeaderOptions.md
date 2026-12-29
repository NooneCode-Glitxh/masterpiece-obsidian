---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ISubPaneHeaderOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ISubPaneHeaderOptions Interface

Options to create a fixed-layout header for a sub pane.

## Properties

### **checkbox**
`checkbox?: ISubPaneHeaderCheckboxOptions;`

Prebaked left: optional multiselect checkbox, rendered before the chevron.

Type: *ISubPaneHeaderCheckboxOptions*

### **clickToExpand**
`clickToExpand?: boolean;`

If false, clicking the non-widget header background does not toggle expand. Default true.

Type: *boolean*

### **menu**
`menu?: IMenuCreationParams[];`

Prebaked right: optional overflow menu entries.

Type: *IMenuCreationParams*[]

### **onMenuClicked**
`onMenuClicked?: (arg0: string) => void;`

Called when a header menu item is clicked.

Type: (arg0: *string*) => *void*
