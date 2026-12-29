---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/CloneMode.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CloneMode Enumeration

An enumeration for the clone modes used when cloning blocks.

## Constants
### **Copy**
`Copy = 0`

Clones the blocks from the source region to the destination, leaving the source intact.
### **ForceCopy**
`ForceCopy = 1`

Clones the blocks from the source region to the destination, allowing the source and destination regions to overlap.
### **Move**
`Move = 2`

Clones the blocks from the source region to the destination and replaces the source region with air.
