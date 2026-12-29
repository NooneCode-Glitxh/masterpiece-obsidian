---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/VoxelShapesReference/Examples/VoxelShapesComponents/shape.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Voxel Shapes Documentation - minecraft:shape

Defines a voxel shape with boxes.


## Voxel Shapes Shape Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| boxes | *not set* | Array of [Boxes](#voxel-shapes-box) items |  | 

### Voxel Shapes Box
Defines a bounding box with min and max coordinates.


#### Voxel Shapes Box Properties

**JSON path:** `boxes`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| max | *not set* | Array of numbers |  | 
| max (Max) | *not set* | [Max (Max)](#max-max) item |  | 
| min | *not set* | Array of numbers |  | 
| min (Min) | *not set* | [Min (Min)](#min-min) item |  | 

#### Max (Max)

##### Max Properties

**JSON path:** `boxes > max`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| x | 0 | Decimal number |  | 
| y | 0 | Decimal number |  | 
| z | 0 | Decimal number |  | 

#### Min (Min)

Same structure as [Max (Max)](#max-max).
