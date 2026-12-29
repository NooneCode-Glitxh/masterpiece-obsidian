---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IBoolPropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IBoolPropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Bool property item

## Properties

### **checkboxIcon**
`checkboxIcon?: string;`

Changes checkbox variant to use a custom icon

Type: *string*

### **hiddenLabel**
`hiddenLabel?: boolean;`

If true label text will be hidden. It will be visible by default.

Type: *boolean*

### **onChange**
`onChange?: (arg0: boolean, arg1: boolean) => void;`

This callback is called when UI control value is changed.

Type: (arg0: *boolean*, arg1: *boolean*) => *void*

### **title**
`title?: LocalizedString;`

Localized title of the text item.

Type: *LocalizedString*

### **tooltip**
`tooltip?: BasicTooltipContent;`

Tooltip description of the property item

Type: *BasicTooltipContent*

### **variant**
`variant?: BoolPropertyItemVariant;`

Determines how we display bool as a UI element. If undefined, it will default to Checkbox.

Type: *BoolPropertyItemVariant*
