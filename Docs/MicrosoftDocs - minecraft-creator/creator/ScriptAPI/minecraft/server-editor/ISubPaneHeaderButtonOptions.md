---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ISubPaneHeaderButtonOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ISubPaneHeaderButtonOptions Interface

Header-local options for an icon button in a sub pane header.

## Properties

### **enabled**
`enabled?: IObservableProp<boolean>;`

Optional observable driving the enabled state of the button.

Type: *IObservableProp<boolean>*

### **icon**
`icon: string;`

Required icon. Header buttons are icon-only.

Type: *string*

### **narrationLabel**
`narrationLabel?: LocalizedString;`

Optional narration label.

Type: *LocalizedString*

### **tooltip**
`tooltip?: BasicTooltipContent;`

Optional tooltip.

Type: *BasicTooltipContent*

### **variant**
`variant?: ButtonVariant;`

Optional button variant.

Type: *ButtonVariant*
