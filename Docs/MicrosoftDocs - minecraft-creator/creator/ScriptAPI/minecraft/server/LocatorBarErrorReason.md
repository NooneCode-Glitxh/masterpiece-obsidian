---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/LocatorBarErrorReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LocatorBarErrorReason Enumeration

Enum representing the different reasons why a locator bar operation may fail.

## Constants
### **WaypointAlreadyExists**
`WaypointAlreadyExists = "WaypointAlreadyExists"`

The waypoint already exists in the locator bar and cannot be added again.
### **WaypointLimitExceeded**
`WaypointLimitExceeded = "WaypointLimitExceeded"`

The maximum number of waypoints has been reached and no more can be added.
### **WaypointNotFound**
`WaypointNotFound = "WaypointNotFound"`

The specified waypoint does not exist in the locator bar.
