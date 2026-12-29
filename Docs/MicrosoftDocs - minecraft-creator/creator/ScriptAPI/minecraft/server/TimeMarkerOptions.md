---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/TimeMarkerOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TimeMarkerOptions Interface

Options for creating time markers for world clocks.

## Properties

### **name**
`name: string;`

The name that the time marker will have. Must have a namespace and use only valid identifier characters. (e.g., 'mypack:my_time_marker').

Type: *string*

### **period**
`period?: number;`

The optional repeat period (in ticks) that the time marker will have. If not specified, the time marker will only occur once.

Type: *number*

Notes:
  - This property has a minimum bound of `0`

### **time**
`time: number;`

The time (in ticks) that the time marker will occur at.

Type: *number*

Notes:
  - This property has a minimum bound of `0`
