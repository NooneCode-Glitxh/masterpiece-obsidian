---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WaypointTextureSelector.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WaypointTextureSelector Interface

Defines how waypoint textures change based on distance. Contains a list of texture bounds that determine which texture is displayed at different distance ranges.

## Properties

### **textureBoundsList**
`textureBoundsList: WaypointTextureBounds[];`

An array of [*@minecraft/server.WaypointTextureBounds*](../../../scriptapi/minecraft/server/WaypointTextureBounds.md) that define which textures are displayed at different distance ranges. The system evaluates these bounds to determine the appropriate texture based on the current distance to the waypoint. The list has a maximum size limit of 16.

Type: [*WaypointTextureBounds*](WaypointTextureBounds.md)[]
