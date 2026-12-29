---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityHealableComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityHealableComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityHealableComponent.md).

## Extends
- [*EntityComponent*](EntityComponent.md)

Defines the interactions with this entity for healing it.

## Properties

### **forceUse**
`read-only forceUse: boolean;`

Determines if an item can be used regardless of the entity being at full health.

Type: *boolean*

Notes:
  - This property can throw errors when used.

## Methods
- [getFeedItems](#getfeeditems)

### **getFeedItems**
`
getFeedItems(): FeedItem[]
`

A set of items that can specifically heal this entity.

**Returns** [*FeedItem*](FeedItem.md)[] - Entity that this component is associated with.
  
Notes:
- This function can throw errors.

## Constants

### **componentId**
`static read-only componentId = "minecraft:healable";`

Type: *string*
