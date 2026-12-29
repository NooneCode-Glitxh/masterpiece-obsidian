---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/GuidePlaneManager.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# GuidePlaneManager Class

## Properties

### **allPlanesVisible**
`allPlanesVisible: boolean;`

Type: *boolean*

Notes:
  - This property can't be edited in restricted-execution mode.

## Methods
- [addPlane](#addplane)
- [addTransientPlane](#addtransientplane)
- [getPlane](#getplane)
- [getPlanes](#getplanes)
- [removePlane](#removeplane)
- [setPlaneColors](#setplanecolors)
- [setPlaneNormal](#setplanenormal)
- [setPlaneOrigin](#setplaneorigin)
- [setPlaneVisibility](#setplanevisibility)

### **addPlane**
`
addPlane(origin: minecraftserver.Vector3, normal: minecraftserver.Vector3, visible: boolean, outlineColor: minecraftserver.RGBA, fillColor: minecraftserver.RGBA): string
`

#### **Parameters**
- **origin**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
- **normal**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
- **visible**: *boolean*
- **outlineColor**: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)
- **fillColor**: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)

**Returns** *string*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **addTransientPlane**
`
addTransientPlane(origin: minecraftserver.Vector3, normal: minecraftserver.Vector3): string
`

#### **Parameters**
- **origin**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
- **normal**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)

**Returns** *string*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **getPlane**
`
getPlane(planeId: string): GuidePlane | undefined
`

#### **Parameters**
- **planeId**: *string*

**Returns** [*GuidePlane*](GuidePlane.md) | *undefined*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **getPlanes**
`
getPlanes(): GuidePlane[]
`

**Returns** [*GuidePlane*](GuidePlane.md)[]
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **removePlane**
`
removePlane(planeId: string): void
`

#### **Parameters**
- **planeId**: *string*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **setPlaneColors**
`
setPlaneColors(planeId: string, outlineColor: minecraftserver.RGBA, fillColor: minecraftserver.RGBA): void
`

#### **Parameters**
- **planeId**: *string*
- **outlineColor**: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)
- **fillColor**: [*@minecraft/server.RGBA*](../../../scriptapi/minecraft/server/RGBA.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **setPlaneNormal**
`
setPlaneNormal(planeId: string, normal: minecraftserver.Vector3): void
`

#### **Parameters**
- **planeId**: *string*
- **normal**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **setPlaneOrigin**
`
setPlaneOrigin(planeId: string, origin: minecraftserver.Vector3): void
`

#### **Parameters**
- **planeId**: *string*
- **origin**: [*@minecraft/server.Vector3*](../../../scriptapi/minecraft/server/Vector3.md)
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.

### **setPlaneVisibility**
`
setPlaneVisibility(planeId: string, visible: boolean): void
`

#### **Parameters**
- **planeId**: *string*
- **visible**: *boolean*
  
Notes:
- This function can't be called in restricted-execution mode.
- This function can throw errors.
