---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IModalDialogManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IModalDialogManager Interface

## Methods
- [activateDialog](#activatedialog)
- [dismissActiveDialog](#dismissactivedialog)
- [registerDialog](#registerdialog)

### **activateDialog**
`
activateDialog(params: ModalDialogActivationParams<T>): IModalDialogActivationRequest
`

Creates a modal activation request for an existing modal template

#### **Parameters**
- **params**: *ModalDialogActivationParams<T>*
  
  Activation parameters

**Returns** *IModalDialogActivationRequest*

### **dismissActiveDialog**
`
dismissActiveDialog(): void
`

Removes the active modal from view

**Returns** *void*

### **registerDialog**
`
registerDialog(params: ModalDialogCreationParams): IModalDialog
`

Creates a custom modal dialog with a property pane

#### **Parameters**
- **params**: *ModalDialogCreationParams*
  
  Creation parameters

**Returns** *IModalDialog*
