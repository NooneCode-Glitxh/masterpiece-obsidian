---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/HotbarEventOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# HotbarEventOptions Interface

Contains additional filtering options for hotbar events.

## Properties

### **allowedSlots**
`allowedSlots?: number[];`

The slot indexes to consider. Values should be between 0 and 8, inclusive. If not specified, all slots are considered.

Type: *number*[]

Notes:
  - This property has a bounds of [`0`, `8`]
