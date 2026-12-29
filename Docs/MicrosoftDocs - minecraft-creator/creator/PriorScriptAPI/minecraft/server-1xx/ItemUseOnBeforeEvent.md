---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ItemUseOnBeforeEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ItemUseOnBeforeEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module.

> [!CAUTION]
> This class is deprecated and will be removed in 2.0.0.
> 
> Use [*@minecraft/server.PlayerInteractWithBlockBeforeEvent*](../../../priorscriptapi/minecraft/server-1xx/PlayerInteractWithBlockBeforeEvent.md) instead.

## Extends
- [*ItemUseOnAfterEvent*](ItemUseOnAfterEvent.md)

Contains information related to an item being used on a block.

## Properties

### **cancel**
`cancel: boolean;`

If set to true, this will cancel the item use behavior.

Type: *boolean*

> [!CAUTION]
> This property is deprecated and will be removed in 2.0.0.
> 
> Use [*@minecraft/server.PlayerInteractWithBlockBeforeEvent*](../../../priorscriptapi/minecraft/server-1xx/PlayerInteractWithBlockBeforeEvent.md) instead.
