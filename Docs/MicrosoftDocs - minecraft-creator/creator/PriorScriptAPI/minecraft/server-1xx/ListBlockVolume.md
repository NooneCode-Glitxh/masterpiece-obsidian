---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ListBlockVolume.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ListBlockVolume Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ListBlockVolume.md).

## Extends
- [*BlockVolumeBase*](BlockVolumeBase.md)

Volume composed of an unordered container of unique block locations.

## Methods
- [constructor](#constructor)
- [add](#add)
- [remove](#remove)

### **constructor**
`
new ListBlockVolume(locations: Vector3[])
`

Creates a new instance of ListBlockVolume.

#### **Parameters**
- **locations**: [*Vector3*](Vector3.md)[]
  
  Initial array of block locations that ListBlockVolume will be constructed with.

**Returns** [*ListBlockVolume*](ListBlockVolume.md)

### **add**
`
add(locations: Vector3[]): void
`

Insert block locations into container.

#### **Parameters**
- **locations**: [*Vector3*](Vector3.md)[]
  
  Array of block locations to be inserted into container.

### **remove**
`
remove(locations: Vector3[]): void
`

Remove block locations from container.

#### **Parameters**
- **locations**: [*Vector3*](Vector3.md)[]
  
  Array of block locations to be removed from container.
