---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IButtonPropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IButtonPropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Button property item

## Properties

### **hiddenLabel**
`hiddenLabel?: boolean;`

If true label text will be hidden. It will be visible by default.

Type: *boolean*

### **icon**
`icon?: string;`

Icon image of the property item.

Type: *string*

### **shrinkToIcon**
`shrinkToIcon?: boolean;`

Shrinks button to icon size if button has an icon.

Type: *boolean*

### **title**
`title?: LocalizedString;`

Localized title of the property item.

Type: *LocalizedString*

### **tooltip**
`tooltip?: BasicTooltipContent;`

Tooltip description of the property item.

Type: *BasicTooltipContent*

### **variant**
`variant?: ButtonVariant;`

The variant for the button. By default it is Primary.

Type: *ButtonVariant*
