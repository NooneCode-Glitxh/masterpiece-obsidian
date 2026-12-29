---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/Seat.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Seat Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/Seat.md).

Describes a particular seating position on this rideable entity.

## Properties

### **lockRiderRotation**
`read-only lockRiderRotation: number;`

Angle in degrees that a rider is allowed to rotate while riding this entity.

Type: *number*

### **maxRiderCount**
`read-only maxRiderCount: number;`

A maximum number of riders that this seat can support.

Type: *number*

### **minRiderCount**
`read-only minRiderCount: number;`

A minimum number of riders that can be placed in this seat position, if this seat is to be filled.

Type: *number*

### **position**
`read-only position: Vector3;`

Physical location of this seat, relative to the entity's location.

Type: [*Vector3*](Vector3.md)

### **seatRotation**
`read-only seatRotation: number;`

Angle in degrees to rotate riders by.

Type: *number*
