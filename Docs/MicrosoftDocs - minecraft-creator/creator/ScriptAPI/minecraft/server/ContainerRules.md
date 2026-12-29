---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ContainerRules.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ContainerRules Interface

Rules that if broken on container operations will throw an error.

## Properties

### **allowedItems**
`allowedItems: string[];`

Defines the items that are exclusively allowed in the container. If empty all items are allowed in the container.

Type: *string*[]

### **allowNestedStorageItems**
`allowNestedStorageItems: boolean;`

Determines whether other storage items can be placed into the container.

Type: *boolean*

### **bannedItems**
`bannedItems: string[];`

Defines the items that are not allowed in the container.

Type: *string*[]

### **weightLimit**
`weightLimit?: number;`

Defines the maximum allowed total weight of all items in the storage item container. If undefined container has no weight limit.

Type: *number*
