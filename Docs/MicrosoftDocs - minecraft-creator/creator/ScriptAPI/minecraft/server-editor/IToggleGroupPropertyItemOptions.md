---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IToggleGroupPropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IToggleGroupPropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Toggle Group property item

## Properties

### **entries**
`entries?: IToggleGroupPropertyItemEntry[];`

List of toggle button entries associated with the property item. If undefined, list will be empty.

Type: *IToggleGroupPropertyItemEntry*[]

### **hiddenEntryLabels**
`hiddenEntryLabels?: boolean;`

If true toggle buttons will be displayed vertically with their labels. If undefined, labels will be hidden.

Type: *boolean*

### **hiddenLabel**
`hiddenLabel?: boolean;`

If true label text will be hidden. It will be visible by default.

Type: *boolean*

### **onChange**
`onChange?: (arg0: number, arg1: number, arg2: IToggleGroupPropertyItemEntry[]) => void;`

This callback is called when UI control value is changed.

Type: (arg0: *number*, arg1: *number*, arg2: *IToggleGroupPropertyItemEntry*[]) => *void*

### **title**
`title?: LocalizedString;`

Localized title of the property item.

Type: *LocalizedString*

### **tooltip**
`tooltip?: BasicTooltipContent;`

Tooltip description of the property item.

Type: *BasicTooltipContent*
