---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IDropdownPropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IDropdownPropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Dropdown property item

## Properties

### **entries**
`entries?: IDropdownPropertyItemEntry[];`

List of dropdown entries associated with the property item. If undefined, list will be empty.

Type: *IDropdownPropertyItemEntry*[]

### **hiddenLabel**
`hiddenLabel?: boolean;`

If true label text will be hidden. It will be visible by default.

Type: *boolean*

### **inlineLabel**
`inlineLabel?: boolean;`

Displays label inline. If undefined, it will be true.

Type: *boolean*

### **maxVisibleEntries**
`maxVisibleEntries?: number;`

Determines how many entries can be displayed before scrolling is enabled, based on available space.

Type: *number*

### **onChange**
`onChange?: (arg0: number, arg1: number, arg2: IDropdownPropertyItemEntry[]) => void;`

This callback is called when UI control value is changed.

Type: (arg0: *number*, arg1: *number*, arg2: *IDropdownPropertyItemEntry*[]) => *void*

### **title**
`title?: LocalizedString;`

Localized title of the property item.

Type: *LocalizedString*

### **tooltip**
`tooltip?: BasicTooltipContent;`

Tooltip description of the property item.

Type: *BasicTooltipContent*
