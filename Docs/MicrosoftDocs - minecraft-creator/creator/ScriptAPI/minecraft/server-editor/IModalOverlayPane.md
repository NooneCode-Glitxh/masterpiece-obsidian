---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IModalOverlayPane.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IModalOverlayPane Interface

## Extends
- *IPane*

A modal overlay pane is displayed over a root pane.

## Properties

### **contentPane**
`contentPane: ISubPanePropertyItem;`

A sub pane that represents content of the modal overlay.

Type: *ISubPanePropertyItem*

### **controlPane**
`controlPane: IModalControlPane;`

A pane that represent modal control elements.

Type: *IModalControlPane*
