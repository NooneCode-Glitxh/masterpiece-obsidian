---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IStringPropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IStringPropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for String property item

## Properties

### **filterProfanity**
`filterProfanity?: boolean;`

If true, profanity filtering will be applied on blur and a warning modal will be shown. The field value will be cleared if profanity is detected.

Type: *boolean*

### **hasClearButton**
`hasClearButton?: boolean;`

Shows clear button for the item. If undefined, it will be true.

Type: *boolean*

### **hiddenLabel**
`hiddenLabel?: boolean;`

If true label text will be hidden. If undefined, the label will be visible by default.

Type: *boolean*

### **inlineLabel**
`inlineLabel?: boolean;`

Displays label inline. If undefined, it will be true.

Type: *boolean*

### **multilineHeight**
`multilineHeight?: number;`

If defined, string will be handled as multiline input.

Type: *number*

### **onChange**
`onChange?: (arg0: string, arg1: string) => void;`

This callback is called when UI control value is changed.

Type: (arg0: *string*, arg1: *string*) => *void*

### **regexPattern**
`regexPattern?: string;`

Optional regular expression pattern to validate string.

Type: *string*

### **title**
`title?: LocalizedString;`

Localized title of the property item.

Type: *LocalizedString*

### **tooltip**
`tooltip?: BasicTooltipContent;`

Tooltip description of the property item.

Type: *BasicTooltipContent*
