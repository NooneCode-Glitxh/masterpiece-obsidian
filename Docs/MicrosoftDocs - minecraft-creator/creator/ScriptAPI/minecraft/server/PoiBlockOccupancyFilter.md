---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PoiBlockOccupancyFilter.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PoiBlockOccupancyFilter Enumeration

Specifies how a block point-of-interest query filters instances by ticket occupancy.

## Constants
### **Any**
`Any = "Any"`

Includes POI instances regardless of their occupancy or available ticket count.
### **Full**
`Full = "Full"`

Includes POI instances with no available tickets.
### **HasVacancy**
`HasVacancy = "HasVacancy"`

Includes POI instances with at least one ticket available to be claimed.
