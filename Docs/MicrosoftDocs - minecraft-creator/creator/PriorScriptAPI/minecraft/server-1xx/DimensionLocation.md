---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/DimensionLocation.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DimensionLocation Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/DimensionLocation.md).

An exact coordinate within the world, including its dimension and location.

## Properties

### **dimension**
`dimension: Dimension;`

Dimension that this coordinate is associated with.

Type: [*Dimension*](Dimension.md)

### **x**
`x: number;`

X component of this dimension-location.

Type: *number*

### **y**
`y: number;`

Y component of this dimension-location.

Type: *number*

### **z**
`z: number;`

Z component of this dimension-location.

Type: *number*
