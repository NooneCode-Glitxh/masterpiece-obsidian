---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ItemReference/Examples/ItemComponents/minecraft_fuel.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Items Documentation - minecraft:fuel

Allows this item to be used as fuel in a furnace to 'cook' other items.

> [!Note]
> This item requires a format version of at least 1.20.0.

## Alternate Simple Representations

This item can also be represented as a `Decimal number`.


## Fuel Properties

|Name       |Default Value |Type |Description |Example Values |
|:----------|:-------------|:----|:-----------|:------------- |
| duration | *not set* | Decimal number | How long in seconds will this fuel cook items for. Value must be >= 0.05. | My Sword Chuck: `3` | 

## Samples

#### [My Sword Chuck](https://github.com/microsoft/minecraft-samples/tree/main/custom_items/behavior_packs/custom_item/items/my_sword_chuck.json)


```json
"minecraft:fuel": {
  "duration": 3
}
```
