---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_balloonable.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:balloonable

Allows this entity to have a balloon attached and defines the conditions and events for this entity when is ballooned.


## Balloonable Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| mass | 1 | Decimal number | Mass that this entity will have when computing balloon pull forces. | 
| max_distance | 10 | Decimal number | Distance in blocks at which the balloon breaks. | 
| on_balloon | *not set* | [Minecraft Event Trigger](../Definitions/NestedTables/triggers.md) | Event to call when this entity is ballooned. | 
| on_unballoon | *not set* | [Minecraft Event Trigger](../Definitions/NestedTables/triggers.md) | Event to call when this entity is unballooned. | 
| soft_distance | 2 | Decimal number | Distance in blocks at which the 'spring' effect that lifts it. | 