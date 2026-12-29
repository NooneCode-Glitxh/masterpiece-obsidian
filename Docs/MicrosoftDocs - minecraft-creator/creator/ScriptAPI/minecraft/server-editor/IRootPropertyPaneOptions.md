---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IRootPropertyPaneOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IRootPropertyPaneOptions Interface

## Extends
- *IPropertyPaneOptions*

The options to create a root pane.

## Properties

### **contentBadgeId**
`contentBadgeId?: string;`

Optional content badge identifier associated with the root pane.

Type: *string*

### **icon**
`icon?: string;`

Pane icon shown in front of the pane header

Type: *string*

### **location**
`location?: RootPaneLocation;`

Determines how root pane will be displayed in the UI.

Type: *RootPaneLocation*

### **scrollable**
`scrollable?: boolean;`

Determines if the pane is scrollable

Type: *boolean*
