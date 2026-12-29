---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/ITimelinePlayerOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ITimelinePlayerOptions Interface

## Extends
- *IPropertyItemOptionsBase*

Optional properties for a Timeline Player pane

## Properties

### **duration**
`duration?: number;`

Total duration in seconds.

Type: *number*

### **groups**
`groups?: ITimelinePlayerGroup[];`

Group entries for the dropdown.

Type: *ITimelinePlayerGroup*[]

### **hideGroupDropdown**
`hideGroupDropdown?: boolean;`

Hides the group dropdown. Use when there is only ever one group, so the dropdown would offer the user nothing to choose between.

Type: *boolean*

### **onDurationChanged**
`onDurationChanged?: (arg0: number) => void;`

Callback triggered when the total duration changes (e.g. via the timeline drag handle).

Type: (arg0: *number*) => *void*

### **onGroupChanged**
`onGroupChanged?: (arg0: string) => void;`

Callback triggered when the group selection changes.

Type: (arg0: *string*) => *void*

### **onPlayStopToggled**
`onPlayStopToggled?: () => void;`

Callback triggered when the play/stop toggle is clicked.

Type: () => *void*

### **onRedistributeClicked**
`onRedistributeClicked?: () => void;`

Callback triggered when the redistribute button is clicked.

Type: () => *void*

### **onTimeChanged**
`onTimeChanged?: (arg0: number, arg1: number) => void;`

Callback triggered when the playhead time changes.

Type: (arg0: *number*, arg1: *number*) => *void*

### **playbackState**
`playbackState?: TimelinePlayerPlaybackState;`

Initial playback state.

Type: *TimelinePlayerPlaybackState*

### **playTooltip**
`playTooltip?: BasicTooltipContent;`

Tooltip shown when hovering the play/stop toggle.

Type: *BasicTooltipContent*

### **precision**
`precision?: number;`

Decimal precision for keyframe time values.

Type: *number*

### **redistributeTooltip**
`redistributeTooltip?: BasicTooltipContent;`

Tooltip shown when hovering the redistribute button.

Type: *BasicTooltipContent*

### **selectedGroupId**
`selectedGroupId?: string;`

Initially selected group identifier.

Type: *string*
