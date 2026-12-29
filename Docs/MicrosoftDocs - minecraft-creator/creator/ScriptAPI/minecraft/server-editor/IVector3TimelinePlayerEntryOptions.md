---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IVector3TimelinePlayerEntryOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IVector3TimelinePlayerEntryOptions Interface

Optional properties for a Vector3 timeline entry inside a Timeline Player pane

## Properties

### **keyframes**
`keyframes?: IVector3Keyframe[];`

Initial keyframe entries for this timeline.

Type: *IVector3Keyframe*[]

### **onKeyframeAdded**
`onKeyframeAdded?: (arg0: IVector3Keyframe) => void;`

Callback triggered when a keyframe is added.

Type: (arg0: *IVector3Keyframe*) => *void*

### **onKeyframeChanged**
`onKeyframeChanged?: (arg0: IVector3Keyframe) => void;`

Callback triggered when a keyframe is moved or its value changes.

Type: (arg0: *IVector3Keyframe*) => *void*

### **onKeyframeRemoved**
`onKeyframeRemoved?: (arg0: IVector3Keyframe) => void;`

Callback triggered when a keyframe is removed.

Type: (arg0: *IVector3Keyframe*) => *void*

### **onKeyframeSelected**
`onKeyframeSelected?: (arg0: IVector3Keyframe) => void;`

Callback triggered when a keyframe is selected.

Type: (arg0: *IVector3Keyframe*) => *void*

### **title**
`title?: LocalizedString;`

Display title shown next to the entry's graph.

Type: *LocalizedString*
