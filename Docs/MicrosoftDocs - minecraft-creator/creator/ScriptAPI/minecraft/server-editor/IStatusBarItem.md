---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IStatusBarItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IStatusBarItem Interface

## Properties

### **id**
`read-only id: string;`

Unique ID for the item.

Type: *string*

## Methods
- [getValue](#getvalue)
- [setClipboardValue](#setclipboardvalue)
- [setDisplayIcon](#setdisplayicon)
- [setEnabled](#setenabled)
- [setValue](#setvalue)

### **getValue**
`
getValue(): LocalizedString
`

Returns the current display value of the item.

**Returns** *LocalizedString*

### **setClipboardValue**
`
setClipboardValue(value: LocalizedString | undefined): void
`

Updates the value copied to the clipboard. Set to undefined to copy the display value.

#### **Parameters**
- **value**: *LocalizedString* | *undefined*
  
  New clipboard value, or undefined to use the display value.

**Returns** *void*

### **setDisplayIcon**
`
setDisplayIcon(icon: string): void
`

Updates the icon displayed in the status bar.

#### **Parameters**
- **icon**: *string*

**Returns** *void*

### **setEnabled**
`
setEnabled(enabled: boolean): void
`

Updates whether the item is displayed in the status bar.

#### **Parameters**
- **enabled**: *boolean*

**Returns** *void*

### **setValue**
`
setValue(value: LocalizedString): void
`

Updates the display value of the item.

#### **Parameters**
- **value**: *LocalizedString*
  
  New display value.

**Returns** *void*
