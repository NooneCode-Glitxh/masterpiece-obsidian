---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IPaneManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IPaneManager Interface

Manager for creating and controlling property panes.

## Methods
- [createIntroductionPane](#createintroductionpane)
- [createRootPane](#createrootpane)

### **createIntroductionPane**
`
createIntroductionPane(options: IIntroductionPaneOptions): IIntroductionPane
`

Create a pane to be shown on the introduction window

#### **Parameters**
- **options**: *IIntroductionPaneOptions*

**Returns** *IIntroductionPane*

### **createRootPane**
`
createRootPane(options: IRootPropertyPaneOptions): IRootPropertyPane
`

Create a root pane

#### **Parameters**
- **options**: *IRootPropertyPaneOptions*

**Returns** *IRootPropertyPane*
