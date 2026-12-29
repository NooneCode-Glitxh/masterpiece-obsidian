---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/LocationWaypoint.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LocationWaypoint Class

## Extends
- [*Waypoint*](Waypoint.md)

Waypoint that points to a fixed location in the world. Unlike entity waypoints, location waypoints always remain valid and their position can be updated.

## Methods
- [constructor](#constructor)
- [setDimensionLocation](#setdimensionlocation)

### **constructor**
`
new LocationWaypoint(dimensionLocation: DimensionLocation, textureSelector: WaypointTextureSelector, color?: RGB)
`

#### **Parameters**
- **dimensionLocation**: [*DimensionLocation*](DimensionLocation.md)
- **textureSelector**: [*WaypointTextureSelector*](WaypointTextureSelector.md)
- **color**?: [*RGB*](RGB.md) = `null`

**Returns** [*LocationWaypoint*](LocationWaypoint.md)
  
Notes:
- This function can throw errors.
  - Throws [*InvalidWaypointTextureSelectorError*](InvalidWaypointTextureSelectorError.md)

### **setDimensionLocation**
`
setDimensionLocation(dimensionLocation: DimensionLocation): void
`

Updates the dimension and location that this waypoint points to.

#### **Parameters**
- **dimensionLocation**: [*DimensionLocation*](DimensionLocation.md)
  
  The new [*@minecraft/server.DimensionLocation*](../../../scriptapi/minecraft/server/DimensionLocation.md) (dimension and coordinates) for the waypoint.
  
Notes:
- This function can't be called in restricted-execution mode.
