---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IActionBarItemCreationParams.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IActionBarItemCreationParams Interface

Properties required to create an Action Bar item.

## Properties

### **contentBadgeId**
`contentBadgeId?: string;`

Optional content badge identifier associated with the item.

Type: *string*

### **enabled**
`enabled?: boolean;`

Initial enabled state of the item. If not defined, default is true.

Type: *boolean*

### **executeOnAdd**
`executeOnAdd?: boolean;`

Sets whether the Action Bar Item's execute is run when it is added to the Action Bar. If not defined, default is false.

Type: *boolean*

### **icon**
`icon: string;`

Icon resource for the item.

Type: *string*

### **iconAnimation**
`iconAnimation?: ImageAnimationData;`

Animation data for sprite sheet icon image

Type: *ImageAnimationData*

### **label**
`label: string;`

Text label for item.

Type: *string*

### **tooltipDescription**
`tooltipDescription?: string;`

Tooltip description for the item.

Type: *string*

### **tooltipTitle**
`tooltipTitle?: string;`

Tooltip title for the item.

Type: *string*
