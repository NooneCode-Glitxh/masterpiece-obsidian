---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/INumberPropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# INumberPropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Number property item

## Properties

### **hiddenLabel**
`hiddenLabel?: boolean;`

If true label text will be hidden. If undefined, the label will be visible by default.

Type: *boolean*

### **isInteger**
`isInteger?: boolean;`

If we should treat the number as integer. By default is false.

Type: *boolean*

### **max**
`max?: number;`

The min possible number. If undefined, Number.MAX_SAFE_INTEGER will be used.

Type: *number*

### **min**
`min?: number;`

The min possible number. If undefined, Number.MIN_SAFE_INTEGER will be used.

Type: *number*

### **onChange**
`onChange?: (arg0: number, arg1: number) => void;`

This callback is called when UI control value is changed.

Type: (arg0: *number*, arg1: *number*) => *void*

### **title**
`title?: LocalizedString;`

Localized title of the property item.

Type: *LocalizedString*

### **tooltip**
`tooltip?: BasicTooltipContent;`

Tooltip description of the property item.

Type: *BasicTooltipContent*

### **variant**
`variant?: NumberPropertyItemVariant;`

Determines how we display bool as a UI element. If undefined, it will default to InputField.

Type: *NumberPropertyItemVariant*
