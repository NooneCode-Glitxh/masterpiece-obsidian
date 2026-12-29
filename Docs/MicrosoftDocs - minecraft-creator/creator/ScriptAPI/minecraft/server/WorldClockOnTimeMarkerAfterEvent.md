---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WorldClockOnTimeMarkerAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WorldClockOnTimeMarkerAfterEvent Class

Contains information related to when the time of a [*@minecraft/server.WorldClock*](../../../scriptapi/minecraft/server/WorldClock.md) hits a [*@minecraft/server.TimeMarker*](../../../scriptapi/minecraft/server/TimeMarker.md).

## Properties

### **clock**
`read-only clock: WorldClock;`

The world clock that hit a time marker.

Type: [*WorldClock*](WorldClock.md)

### **timeMarker**
`read-only timeMarker: TimeMarker;`

The time marker that was hit by the world clock.

Type: [*TimeMarker*](TimeMarker.md)
