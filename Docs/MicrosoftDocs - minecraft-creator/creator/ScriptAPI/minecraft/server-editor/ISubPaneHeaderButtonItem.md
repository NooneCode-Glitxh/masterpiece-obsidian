---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ISubPaneHeaderButtonItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ISubPaneHeaderButtonItem Interface

## Extends
- *ISubPaneHeaderItem*

A curated, icon-only button in a sub pane header.

## Methods
- [replaceAction](#replaceaction)
- [setIcon](#seticon)

### **replaceAction**
`
replaceAction(action: RegisteredAction<NoArgsAction>): void
`

Replaces the action assigned to the button.

#### **Parameters**
- **action**: *RegisteredAction<NoArgsAction>*
  
  New action.

**Returns** *void*

### **setIcon**
`
setIcon(icon: string): void
`

Updates the icon of the button.

#### **Parameters**
- **icon**: *string*
  
  New icon.

**Returns** *void*
