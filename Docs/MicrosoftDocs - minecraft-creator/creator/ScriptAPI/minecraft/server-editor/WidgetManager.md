---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/WidgetManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WidgetManager Class

## Methods
- [createGroup](#creategroup)
- [deleteGroup](#deletegroup)

### **createGroup**
`
createGroup(options?: WidgetGroupCreateOptions): WidgetGroup
`

#### **Parameters**
- **options**?: [*WidgetGroupCreateOptions*](WidgetGroupCreateOptions.md) = `null`

**Returns** [*WidgetGroup*](WidgetGroup.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **deleteGroup**
`
deleteGroup(groupToDelete: WidgetGroup): void
`

#### **Parameters**
- **groupToDelete**: [*WidgetGroup*](WidgetGroup.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
