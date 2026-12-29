---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WorldClockTimeMarkerEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WorldClockTimeMarkerEventOptions Interface

Contains parameters for world clock time marker events that filters out which events are passed to the provided callback.

## Properties

### **clock**
`clock: string;`

The name of the world clock that this event should fire for.

Type: *string*

### **timeMarker**
`timeMarker?: string;`

The name of the time marker that this event should fire for. If undefined, the event will fire for all time markers on the world clock.

Type: *string*
