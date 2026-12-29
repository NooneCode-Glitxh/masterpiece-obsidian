---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ItemReference/Examples/ItemComponents/minecraft_use_animation.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Items Documentation - minecraft:use_animation

Use_animation specifies which animation is played when the player uses the item.

> [!Note]
> This item requires a format version of at least 1.20.30.

## Alternate Simple Representations

This item can also be represented as a `String`.


## Use Animation Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| value | *not set* | String | Specifies which animation to play when the item is used. | 

## Samples

#### [Apple](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/items/apple.json)


```json
"minecraft:use_animation": "eat"
```
