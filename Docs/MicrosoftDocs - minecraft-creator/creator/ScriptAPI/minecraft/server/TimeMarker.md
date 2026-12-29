---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/TimeMarker.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TimeMarker Class

A named point in time on a world clock that can occur once or periodically.

## Properties

### **name**
`read-only name: string;`

The identifier that represents this time marker.

Type: *string*

### **period**
`read-only period?: number;`

The interval (in ticks) at which the time marker repeats. If not specified, the time marker will only occur once.

Type: *number*

Notes:
  - This property can throw errors when used.
    - Throws [*WorldClockInvalidTimeMarkerError*](WorldClockInvalidTimeMarkerError.md)

### **time**
`read-only time: number;`

The time (in ticks) that the time marker occurs at on a world clock.

Type: *number*

Notes:
  - This property can throw errors when used.
    - Throws [*WorldClockInvalidTimeMarkerError*](WorldClockInvalidTimeMarkerError.md)
