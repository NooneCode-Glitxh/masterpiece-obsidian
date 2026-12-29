---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IContentBadgeManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IContentBadgeManager Interface

## Methods
- [registerBadge](#registerbadge)
- [unregisterBadge](#unregisterbadge)

### **registerBadge**
`
registerBadge(id: string, iteration?: number): void
`

Register a badge to highlight a content.

#### **Parameters**
- **id**: *string*
  
  The badge identifier
- **iteration**?: *number*
  
  The iteration number (default: 0)

**Returns** *void*

### **unregisterBadge**
`
unregisterBadge(id: string): void
`

Unregister a badge.

#### **Parameters**
- **id**: *string*
  
  The badge identifier to unregister

**Returns** *void*
