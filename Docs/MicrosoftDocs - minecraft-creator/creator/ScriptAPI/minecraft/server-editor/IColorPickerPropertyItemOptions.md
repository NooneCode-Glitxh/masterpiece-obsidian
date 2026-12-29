---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IColorPickerPropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IColorPickerPropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Color Picker property item

## Properties

### **hiddenAlpha**
`hiddenAlpha?: boolean;`

If true alpha control will be hidden. If undefined, it will default to false.

Type: *boolean*

### **hiddenLabel**
`hiddenLabel?: boolean;`

If true label text will be hidden. It will be visible by default.

Type: *boolean*

### **onChange**
`onChange?: (arg0: minecraftserver.RGBA, arg1: minecraftserver.RGBA) => void;`

This callback is called when UI control value is changed.

Type: (arg0: *minecraftserver.RGBA*, arg1: *minecraftserver.RGBA*) => *void*

### **title**
`title?: LocalizedString;`

Localized title of the property item.

Type: *LocalizedString*

### **tooltip**
`tooltip?: LocalizedString;`

Tooltip description of the property item.

Type: *LocalizedString*

### **variant**
`variant?: ColorPickerPropertyItemVariant;`

The variant for the button. By default it is Primary.

Type: *ColorPickerPropertyItemVariant*
