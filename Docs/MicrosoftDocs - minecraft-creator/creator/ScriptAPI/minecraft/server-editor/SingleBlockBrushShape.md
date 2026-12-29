---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/SingleBlockBrushShape.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SingleBlockBrushShape Class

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
new SingleBlockBrushShape()
`

Constructs a new instance of the `SingleBlockBrushShape` class

**Returns** *SingleBlockBrushShape*

### **applySetting**
`
applySetting(_settings: BrushShapeSettings): void
`

#### **Parameters**
- **_settings**: *BrushShapeSettings*

**Returns** *void*

### **calculateBounds**
`
calculateBounds(): minecraftserver.BlockBoundingBox
`

**Returns** *minecraftserver.BlockBoundingBox*

### **createSettingsPane**
`
createSettingsPane(): void
`

### **createShape**
`
createShape(): RelativeVolumeListBlockVolume
`

**Returns** *RelativeVolumeListBlockVolume*

### **createShapeAsync**
`
createShapeAsync(_cancelToken?: {
        cancelled: boolean;
    }, _yieldInterval?: number): Promise<RelativeVolumeListBlockVolume>
`

#### **Parameters**
- **_cancelToken**?: *{
        cancelled: boolean;
    }*
- **_yieldInterval**?: *number*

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
getSettings(): BrushShapeSettings
`

**Returns** *BrushShapeSettings*
