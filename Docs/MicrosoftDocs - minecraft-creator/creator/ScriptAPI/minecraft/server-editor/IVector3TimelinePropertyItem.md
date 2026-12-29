---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/IVector3TimelinePropertyItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# IVector3TimelinePropertyItem Interface

## Extends
- *IPropertyItemBase*

A property item which supports Vector3 Timeline properties

## Methods
- [addNode](#addnode)
- [getData](#getdata)
- [getTime](#gettime)
- [removeNode](#removenode)
- [setBounds](#setbounds)
- [setPrecision](#setprecision)
- [setTime](#settime)
- [setTitle](#settitle)
- [updateNode](#updatenode)

### **addNode**
`
addNode(data: IVector3TimelinePropertyItemEntry): void
`

Update vector3 timeline entry

#### **Parameters**
- **data**: *IVector3TimelinePropertyItemEntry*
  
  New vector3 node.

**Returns** *void*

### **getData**
`
getData(): IVector3TimelinePropertyItemEntry[]
`

Get the list of nodes in the property item.

**Returns** *IVector3TimelinePropertyItemEntry*[]

### **getTime**
`
getTime(): number
`

Get time current time value on the slider.

**Returns** *number*

### **removeNode**
`
removeNode(data: IVector3TimelinePropertyItemEntry): void
`

Remove vector3 node

#### **Parameters**
- **data**: *IVector3TimelinePropertyItemEntry*
  
  Node to be removed.

**Returns** *void*

### **setBounds**
`
setBounds(bounds: {
        minValue: number;
        maxValue: number;
    }): void
`

Updates data entries value bounds.

#### **Parameters**
- **bounds**: *{
        minValue: number;
        maxValue: number;
    }*

**Returns** *void*

### **setPrecision**
`
setPrecision(precision: number): void
`

Set custom decimal precision for the calculations

#### **Parameters**
- **precision**: *number*

**Returns** *void*

### **setTime**
`
setTime(time: number): void
`

Set time line slider value to a new value

#### **Parameters**
- **time**: *number*
  
  The new time value.

**Returns** *void*

### **setTitle**
`
setTitle(title: LocalizedString): void
`

Updates title of the property item.

#### **Parameters**
- **title**: *LocalizedString*
  
  New title.

**Returns** *void*

### **updateNode**
`
updateNode(data: IVector3TimelinePropertyItemEntry): void
`

Update node value

#### **Parameters**
- **data**: *IVector3TimelinePropertyItemEntry*
  
  Node to be updated.

**Returns** *void*
