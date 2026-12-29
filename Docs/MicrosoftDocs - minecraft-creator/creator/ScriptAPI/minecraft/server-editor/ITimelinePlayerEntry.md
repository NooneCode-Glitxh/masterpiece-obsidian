---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ITimelinePlayerEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ITimelinePlayerEntry Interface

Common interface for all entries owned by a Timeline Player pane

## Properties

### **id**
`read-only id: string;`

Unique identifier for the entry.

Type: *string*

### **paneId**
`read-only paneId: string;`

Identifier of the parent Timeline Player pane.

Type: *string*

### **title**
`read-only title: LocalizedString | undefined;`

Display title shown next to the entry's graph.

Type: *LocalizedString* | *undefined*

## Methods
- [setTitle](#settitle)

### **setTitle**
`
setTitle(title: LocalizedString | undefined): void
`

Updates title of the entry.

#### **Parameters**
- **title**: *LocalizedString* | *undefined*
  
  New title.

**Returns** *void*
