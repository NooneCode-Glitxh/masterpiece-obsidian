---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/EllipsoidBrushShape.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EllipsoidBrushShape Class

## Extends
- *BrushShape*

## Methods
- [constructor](#(constructor))
- [applySetting](#applysetting)
- [calculateBounds](#calculatebounds)
- [createSettingsPane](#createsettingspane)
- [createShape](#createshape)
- [createShapeAsync](#createshapeasync)
- [createShapeAsyncTask](#createshapeasynctask)
- [estimateBlockCount](#estimateblockcount)
- [getSettings](#getsettings)

### **constructor**
`
new EllipsoidBrushShape(settings?: {
        uniform?: boolean;
        radius?: number;
        width?: number;
        height?: number;
        depth?: number;
        minRadius?: number;
        maxRadius?: number;
        xRotation?: number;
        yRotation?: number;
        zRotation?: number;
        hollow?: boolean;
        thickness?: number;
        enableHollowSettings?: boolean;
    })
`

Constructs a new instance of the `EllipsoidBrushShape` class

#### **Parameters**
- **settings**?: *{
        uniform?: boolean;
        radius?: number;
        width?: number;
        height?: number;
        depth?: number;
        minRadius?: number;
        maxRadius?: number;
        xRotation?: number;
        yRotation?: number;
        zRotation?: number;
        hollow?: boolean;
        thickness?: number;
        enableHollowSettings?: boolean;
    }*

**Returns** *EllipsoidBrushShape*

### **applySetting**
`
applySetting(brushSettings: EllipsoidBrushShapeSettings): void
`

#### **Parameters**
- **brushSettings**: *EllipsoidBrushShapeSettings*

**Returns** *void*

### **calculateBounds**
`
calculateBounds(): minecraftserver.BlockBoundingBox
`

**Returns** *minecraftserver.BlockBoundingBox*

### **createSettingsPane**
`
createSettingsPane(parentPane: IPropertyPane, onSettingsChange?: () => void, flatLayout?: boolean): ISubPanePropertyItem
`

#### **Parameters**
- **parentPane**: *IPropertyPane*
- **onSettingsChange**?: () => *void*
- **flatLayout**?: *boolean*

**Returns** *ISubPanePropertyItem*

### **createShape**
`
createShape(): RelativeVolumeListBlockVolume
`

**Returns** *RelativeVolumeListBlockVolume*

### **createShapeAsync**
`
createShapeAsync(cancelToken?: {
        cancelled: boolean;
    }, yieldInterval?: number): Promise<RelativeVolumeListBlockVolume>
`

#### **Parameters**
- **cancelToken**?: *{
        cancelled: boolean;
    }*
- **yieldInterval**?: *number*

**Returns** *Promise<RelativeVolumeListBlockVolume>*

### **createShapeAsyncTask**
`
createShapeAsyncTask(_blockUtils: BlockUtilityTasks, _yieldInterval?: number): BrushShapeTaskRequest
`

#### **Parameters**
- **_blockUtils**: *BlockUtilityTasks*
- **_yieldInterval**?: *number*

**Returns** *BrushShapeTaskRequest*

### **estimateBlockCount**
`
estimateBlockCount(): number
`

**Returns** *number*

### **getSettings**
`
getSettings(): EllipsoidBrushShapeSettings
`

**Returns** *EllipsoidBrushShapeSettings*
