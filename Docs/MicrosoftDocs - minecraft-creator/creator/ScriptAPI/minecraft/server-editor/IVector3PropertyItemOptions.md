---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IVector3PropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IVector3PropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Vector3 property item

## Properties

### **hasClearButton**
`hasClearButton?: boolean;`

Shows clear button for the item. If undefined, it will be true.

Type: *boolean*

### **hiddenLabel**
`hiddenLabel?: boolean;`

If true label text will be hidden. It will be visible by default.

Type: *boolean*

### **hideYAxis**
`hideYAxis?: boolean;`

Hides Y axis input field. If undefined, it will be false.

Type: *boolean*

### **isInteger**
`isInteger?: boolean;`

If we should treat the Vector3 properties as integer values. By default is false.

Type: *boolean*

### **max**
`max?: Partial<minecraftserver.Vector3>;`

The min possible limits. If undefined, Number.MAX_SAFE_INTEGER will be used.

Type: *Partial<minecraftserver.Vector3>*

### **min**
`min?: Partial<minecraftserver.Vector3>;`

The min possible limits. If undefined, Number.MIN_SAFE_INTEGER will be used.

Type: *Partial<minecraftserver.Vector3>*

### **onChange**
`onChange?: (arg0: minecraftserver.Vector3, arg1: minecraftserver.Vector3) => void;`

This callback is called when UI control is changed.

Type: (arg0: *minecraftserver.Vector3*, arg1: *minecraftserver.Vector3*) => *void*

### **title**
`title?: LocalizedString;`

Localized title of the property item

Type: *LocalizedString*

### **tooltip**
`tooltip?: BasicTooltipContent;`

Tooltip description of the property item

Type: *BasicTooltipContent*
