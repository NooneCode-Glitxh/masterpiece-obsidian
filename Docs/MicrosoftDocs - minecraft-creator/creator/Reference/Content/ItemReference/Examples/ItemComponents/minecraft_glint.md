---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ItemReference/Examples/ItemComponents/minecraft_glint.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Items Documentation - minecraft:glint

Determines whether the item has the enchanted glint render effect on it.

> [!Note]
> Renamed from `foil` and released without an experimental toggle in 1.20.30.

> [!Note]
> This item requires a format version of at least 1.20.30.

## Alternate Simple Representations

This item can also be represented as a `Boolean true/false`.


## Glint Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| value | *not set* | Boolean true/false | Whether the item has the enchanted glint render effect. | 

## Samples

#### [Item Depleted Gray Shard](https://github.com/microsoft/minecraft-samples/tree/main/casual_creator/gray_wave/behavior_packs/mikeamm_gwve/items/depleted_gray_shard.item.json)


```json
"minecraft:glint": true
```
