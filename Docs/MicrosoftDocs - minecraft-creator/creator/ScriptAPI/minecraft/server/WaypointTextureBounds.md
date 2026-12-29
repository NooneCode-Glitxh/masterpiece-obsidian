---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WaypointTextureBounds.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WaypointTextureBounds Interface

Defines a texture and the distance range in which it should be displayed. Used within a [*@minecraft/server.WaypointTextureSelector*](../../../scriptapi/minecraft/server/WaypointTextureSelector.md) to create distance-based texture switching.

## Properties

### **lowerBound**
`lowerBound: number;`

The lower distance bound for this texture. The texture is displayed when the distance to the waypoint is greater than this value. Value must be greater than or equal to 0.

Type: *number*

Notes:
  - This property has a minimum bound of `0`

### **texture**
`texture: CustomTexture | WaypointTexture;`

The [*@minecraft/server.WaypointTexture*](../../../scriptapi/minecraft/server/WaypointTexture.md) or [*@minecraft/server.CustomTexture*](../../../scriptapi/minecraft/server/CustomTexture.md) to display within this distance range.

Type: [*CustomTexture*](CustomTexture.md) | [*WaypointTexture*](WaypointTexture.md)

### **upperBound**
`upperBound?: number;`

The upper distance bound for this texture. The texture is displayed when the distance to the waypoint is less than or equal to this value. If undefined, there is no upper limit. Value must be greater than or equal to 0.

Type: *number*

Notes:
  - This property has a minimum bound of `0`
