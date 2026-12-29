---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PrimitiveShapesManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PrimitiveShapesManager Class

Primitive Shapes class used to allow adding and removing text primitives to the world.

## Properties

### **maxShapes**
`read-only maxShapes: number;`

This is the maximum number of allowed primitive shapes.

Type: *number*

## Methods
- [addText](#addtext)
- [getShapes](#getshapes)
- [removeAll](#removeall)
- [removeText](#removetext)

### **addText**
`
addText(text: TextPrimitive, dimension?: Dimension): void
`

Adds a new text primitive to the world.

#### **Parameters**
- **text**: [*TextPrimitive*](TextPrimitive.md)
  
  The text primitive to be added.
- **dimension**?: [*Dimension*](Dimension.md) = `null`
  
Notes:
- This function can throw errors.
  - Throws [*@minecraft/common.EngineError*](../../../scriptapi/minecraft/common/EngineError.md), [*PrimitiveShapeError*](PrimitiveShapeError.md)

### **getShapes**
`
getShapes(options?: PrimitiveShapeQueryOptions): PrimitiveShape[]
`

Fetches and queries all primitive shapes stored in the manager and returns the results as an array of shape handles.

#### **Parameters**
- **options**?: [*PrimitiveShapeQueryOptions*](PrimitiveShapeQueryOptions.md) = `null`
  
  Optional options for querying existing shapes to narrow down the results.

**Returns** [*PrimitiveShape*](PrimitiveShape.md)[]

### **removeAll**
`
removeAll(): void
`

Removes all text primitives from the world.

### **removeText**
`
removeText(text: TextPrimitive): void
`

Removes an instance of a text primitive from the world. This is equivalent to calling remove on the text itself.

#### **Parameters**
- **text**: [*TextPrimitive*](TextPrimitive.md)
