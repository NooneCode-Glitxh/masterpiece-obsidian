---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ItemReference/Examples/ItemComponents/minecraft_hand_equipped.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Items Documentation - minecraft:hand_equipped

The hand_equipped component determines if an item is rendered like a tool while it is in a player's hand.

> [!Note]
> This item requires a format version of at least 1.20.30.

## Alternate Simple Representations

This item can also be represented as a `Boolean true/false`.


## Hand Equipped Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| value | *not set* | Boolean true/false | Determines whether the item is rendered like a tool while in the player's hand. | 

## Samples

#### [AppleEnchanted](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/items/appleEnchanted.json)


```json
"minecraft:hand_equipped": false
```

#### [Breeze Rod](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/items/breeze_rod.json)


```json
"minecraft:hand_equipped": true
```
