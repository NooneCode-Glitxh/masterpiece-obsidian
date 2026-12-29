---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/INumberTimelinePropertyItemOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# INumberTimelinePropertyItemOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for Number Timeline property item

## Properties

### **bounds**
`bounds?: {
        minValue: number;
        maxValue: number;
    };`

The data bounds for the value node property

Type: *{
        minValue: number;
        maxValue: number;
    }*

### **decimalPrecision**
`decimalPrecision?: number;`

Custom precision for the calculations

Type: *number*

### **disableAddRemoveNodes**
`disableAddRemoveNodes?: boolean;`

If true, nodes cannot be added or removed

Type: *boolean*

### **entries**
`entries?: INumberTimelinePropertyItemEntry[];`

List of nodes entries in the color timeline.

Type: *INumberTimelinePropertyItemEntry*[]

### **gridSeparatorSliceCount**
`gridSeparatorSliceCount?: minecraftserver.Vector2;`

The separator slice count for the graph thin lines

Type: *minecraftserver.Vector2*

### **gridSeparatorStepCount**
`gridSeparatorStepCount?: minecraftserver.Vector2;`

The separator step counts for the graph bold lines

Type: *minecraftserver.Vector2*

### **isGraphReadOnly**
`isGraphReadOnly?: boolean;`

True means nodes cannot be dragged or modified

Type: *boolean*

### **onNodeAdded**
`onNodeAdded?: (arg0: INumberTimelinePropertyItemEntry) => void;`

Callback triggered when a new number node is added to the timeline.

Type: (arg0: *INumberTimelinePropertyItemEntry*) => *void*

### **onNodeChanged**
`onNodeChanged?: (arg0: INumberTimelinePropertyItemEntry) => void;`

Callback triggered when a timeline node's number value changes.

Type: (arg0: *INumberTimelinePropertyItemEntry*) => *void*

### **onNodeRemoved**
`onNodeRemoved?: (arg0: INumberTimelinePropertyItemEntry) => void;`

Callback triggered when an number node is removed from the timeline. *

Type: (arg0: *INumberTimelinePropertyItemEntry*) => *void*

### **onTimeChanged**
`onTimeChanged?: (arg0: number, arg1: number) => void;`

This callback is called when UI control time is changed.

Type: (arg0: *number*, arg1: *number*) => *void*

### **title**
`title?: LocalizedString;`

Localized title of the property item

Type: *LocalizedString*
