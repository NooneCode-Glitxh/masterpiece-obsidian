---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ModalDialogCreationParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ModalDialogCreationParams Interface

Represents parameters to create a modal dialog

## Properties

### **canUserDismiss**
`canUserDismiss?: boolean;`

Determines if the panel can be dismissed by the user actions. If undefined, it will be true.

Type: *boolean*

### **height**
`height?: number;`

Panel height for the dialog

Type: *number*

### **onActiveRequestChange**
`onActiveRequestChange?: (arg0: string | undefined) => void;`

Callback to notify changes in active request

Type: (arg0: *string* | *undefined*) => *void*

### **title**
`title?: LocalizedString;`

Dialog title

Type: *LocalizedString*

### **uniqueId**
`uniqueId?: string;`

Optional user defined unique identifier

Type: *string*

### **width**
`width?: number;`

Panel width for the dialog

Type: *number*
