---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IVector3TimelinePlayerEntry.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IVector3TimelinePlayerEntry Interface

## Extends
- *ITimelinePlayerEntry*

A Vector3 timeline entry owned by a Timeline Player pane

## Methods
- [addKeyframe](#addkeyframe)
- [getKeyframes](#getkeyframes)
- [getSelectedKeyframeId](#getselectedkeyframeid)
- [removeKeyframe](#removekeyframe)
- [setKeyframes](#setkeyframes)
- [setSelectedKeyframeId](#setselectedkeyframeid)
- [updateKeyframe](#updatekeyframe)

### **addKeyframe**
`
addKeyframe(keyframe: IVector3Keyframe): void
`

Add a keyframe.

#### **Parameters**
- **keyframe**: *IVector3Keyframe*
  
  Keyframe to add.

**Returns** *void*

### **getKeyframes**
`
getKeyframes(): IVector3Keyframe[]
`

Get the list of keyframes for this entry.

**Returns** *IVector3Keyframe*[]

### **getSelectedKeyframeId**
`
getSelectedKeyframeId(): string | undefined
`

Get the currently selected keyframe identifier for this entry, or undefined if no keyframe in this entry is selected.

**Returns** *string* | *undefined*

### **removeKeyframe**
`
removeKeyframe(id: string): void
`

Remove a keyframe by its identifier.

#### **Parameters**
- **id**: *string*
  
  Identifier of the keyframe to remove.

**Returns** *void*

### **setKeyframes**
`
setKeyframes(keyframes: IVector3Keyframe[]): void
`

Bulk replace all keyframes.

#### **Parameters**
- **keyframes**: *IVector3Keyframe*[]
  
  New set of keyframes.

**Returns** *void*

### **setSelectedKeyframeId**
`
setSelectedKeyframeId(keyframeId: string | undefined): void
`

Set the selected keyframe for this entry.

#### **Parameters**
- **keyframeId**: *string* | *undefined*
  
  Identifier of the keyframe to select, or undefined to deselect.

**Returns** *void*

### **updateKeyframe**
`
updateKeyframe(keyframe: IVector3Keyframe): void
`

Update an existing keyframe. Matched by the id field.

#### **Parameters**
- **keyframe**: *IVector3Keyframe*
  
  Keyframe with updated time/value.

**Returns** *void*
