---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/FeedItem.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# FeedItem Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/FeedItem.md).

As part of the Healable component, represents a specific item that can be fed to an entity to cause health effects.

## Properties

### **healAmount**
`read-only healAmount: number;`

The amount of health this entity gains when fed this item. This number is an integer starting at 0. Sample values can go as high as 40.

Type: *number*

### **item**
`read-only item: string;`

Identifier of type of item that can be fed. If a namespace is not specified, 'minecraft:' is assumed. Example values include 'wheat' or 'golden_apple'.

Type: *string*

## Methods
- [getEffects](#geteffects)

### **getEffects**
`
getEffects(): FeedItemEffect[]
`

As part of the Healable component, an optional collection of side effects that can occur from being fed an item.

**Returns** [*FeedItemEffect*](FeedItemEffect.md)[]
