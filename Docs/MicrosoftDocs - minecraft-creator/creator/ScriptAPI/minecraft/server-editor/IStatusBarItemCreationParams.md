---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IStatusBarItemCreationParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IStatusBarItemCreationParams Interface

Properties required to create a status bar item

## Properties

### **clipboardValue**
`clipboardValue?: LocalizedString;`

Value copied to the clipboard. If omitted, the display value is copied.

Type: *LocalizedString*

### **description**
`description?: LocalizedString;`

Description shown when hovering over the item in Status Bar Options.

Type: *LocalizedString*

### **displayIcon**
`displayIcon: string;`

Icon resource displayed in the status bar.

Type: *string*

### **displayType**
`displayType: StatusBarItemDisplayType;`

Fields shown for this item. Values can be combined as a bitmask.

Type: *StatusBarItemDisplayType*

### **enabled**
`enabled?: boolean;`

Initial enabled state. If not defined, defaults to true.

Type: *boolean*

### **fixedWidthEnabled**
`fixedWidthEnabled?: boolean;`

Whether the item uses a fixed width. If not defined, defaults to false.

Type: *boolean*

### **fixedWidthRatio**
`fixedWidthRatio?: number;`

Desired width as a fraction of the status bar. If not defined, defaults to 0.1 when enabled.

Type: *number*

### **label**
`label: LocalizedString;`

Text label for the item.

Type: *LocalizedString*

### **registryIcon**
`registryIcon?: string;`

Icon resource displayed in the status bar controls. Defaults to informationIcon.

Type: *string*

### **sortOrder**
`sortOrder?: number;`

Sort order for the item. If not defined, defaults to 0.

Type: *number*

### **value**
`value: LocalizedString;`

Display value for the item.

Type: *LocalizedString*

### **visible**
`visible?: boolean;`

Initial selection in the status bar controls. If not defined, defaults to true.

Type: *boolean*
