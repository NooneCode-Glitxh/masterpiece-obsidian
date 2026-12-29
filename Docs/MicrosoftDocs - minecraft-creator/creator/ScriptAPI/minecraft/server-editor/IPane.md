---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IPane.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IPane Interface

Pane represents a container for UI components.

## Properties

### **id**
`read-only id: string;`

Unique identifier for the pane.

Type: *string*

### **visible**
`visible: boolean;`

Check visibility of the pane

Type: *boolean*

## Methods
- [hide](#hide)
- [show](#show)

### **hide**
`
hide(): void
`

Hide the pane.

**Returns** *void*

### **show**
`
show(): void
`

Show the pane and all of its items.

**Returns** *void*
