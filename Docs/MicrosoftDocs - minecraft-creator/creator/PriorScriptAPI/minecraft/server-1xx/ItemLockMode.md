---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemLockMode.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemLockMode Enumeration (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ItemLockMode.md).

Describes how an an item can be moved within a container.

## Constants
### **inventory**
`inventory = "inventory"`

The item cannot be dropped or crafted with.
### **none**
`none = "none"`

The item has no container restrictions.
### **slot**
`slot = "slot"`

The item cannot be moved from its slot, dropped or crafted with.
