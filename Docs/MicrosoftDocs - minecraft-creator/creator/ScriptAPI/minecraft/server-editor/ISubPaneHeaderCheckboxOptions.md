---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ISubPaneHeaderCheckboxOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ISubPaneHeaderCheckboxOptions Interface

Options for the prebaked multiselect checkbox displayed at the start of a header sub pane.

## Properties

### **onChange**
`onChange?: (arg0: boolean) => void;`

Called when the user toggles the checkbox.

Type: (arg0: *boolean*) => *void*

### **value**
`value: IObservableProp<boolean>;`

Observable driving the checked state of the checkbox.

Type: *IObservableProp<boolean>*
