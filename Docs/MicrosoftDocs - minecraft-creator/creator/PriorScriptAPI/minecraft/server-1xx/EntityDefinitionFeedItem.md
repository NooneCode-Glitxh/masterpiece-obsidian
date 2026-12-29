---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityDefinitionFeedItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityDefinitionFeedItem Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityDefinitionFeedItem.md).

As part of the Ageable component, represents a set of items that can be fed to an entity and the rate at which that causes them to grow.

## Properties

### **growth**
`read-only growth: number;`

The amount by which an entity's age will increase when fed this item. Values usually range between 0 and 1.

Type: *number*

### **item**
`read-only item: string;`

Identifier of type of item that can be fed. If a namespace is not specified, 'minecraft:' is assumed. Example values include 'wheat' or 'golden_apple'.

Type: *string*
