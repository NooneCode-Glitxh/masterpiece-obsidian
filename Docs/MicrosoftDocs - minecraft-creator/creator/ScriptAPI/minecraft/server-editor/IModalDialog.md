---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IModalDialog.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IModalDialog Interface

## Properties

### **activeRequestId**
`read-only activeRequestId: string | undefined;`

Identifier for the active request for this dialog

Type: *string* | *undefined*

### **contentPane**
`read-only contentPane: IPropertyPane;`

Custom pane layout for the dialog

Type: *IPropertyPane*

### **controlPane**
`read-only controlPane: IModalControlPane;`

Custom pane layout for the dialog

Type: *IModalControlPane*

### **id**
`read-only id: string;`

Unique identifier for the dialog

Type: *string*

### **title**
`read-only title: LocalizedString | undefined;`

Title of the dialog

Type: *LocalizedString* | *undefined*

## Methods
- [sendDismiss](#senddismiss)
- [sendResponse](#sendresponse)
- [setTitle](#settitle)

### **sendDismiss**
`
sendDismiss(): void
`

Dispatches a dismiss message to the active request if it is available

**Returns** *void*

### **sendResponse**
`
sendResponse(response: ModalDialogCustomResponse): void
`

Dispatches a response message to the active request if it is available

#### **Parameters**
- **response**: *ModalDialogCustomResponse*
  
  Response message to be handled by the active request

**Returns** *void*

### **setTitle**
`
setTitle(title: LocalizedString | undefined): void
`

Updates the title of the modal dialog

#### **Parameters**
- **title**: *LocalizedString* | *undefined*
  
  New title

**Returns** *void*
