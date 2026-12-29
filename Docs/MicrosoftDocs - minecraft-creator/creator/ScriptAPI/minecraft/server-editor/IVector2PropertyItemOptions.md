---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IVector2PropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IVector2PropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Vector2 property item

## Properties

### **hasClearButton**
`hasClearButton?: boolean;`

Shows clear button for the item. If undefined, it will be true.

Type: *boolean*

### **hiddenLabel**
`hiddenLabel?: boolean;`

If true label text will be hidden. It will be visible by default.

Type: *boolean*

### **isInteger**
`isInteger?: boolean;`

If we should treat the Vector2 properties as integer values. By default is false.

Type: *boolean*

### **max**
`max?: Partial<minecraftserver.Vector2>;`

The min possible limits. If undefined, Number.MAX_SAFE_INTEGER will be used.

Type: *Partial<minecraftserver.Vector2>*

### **min**
`min?: Partial<minecraftserver.Vector2>;`

The min possible limits. If undefined, Number.MIN_SAFE_INTEGER will be used.

Type: *Partial<minecraftserver.Vector2>*

### **onChange**
`onChange?: (arg0: minecraftserver.Vector2, arg1: minecraftserver.Vector2) => void;`

This callback is called when UI control is changed.

Type: (arg0: *minecraftserver.Vector2*, arg1: *minecraftserver.Vector2*) => *void*

### **title**
`title?: LocalizedString;`

Localized title of the property item

Type: *LocalizedString*

### **tooltip**
`tooltip?: BasicTooltipContent;`

Tooltip description of the property item

Type: *BasicTooltipContent*
