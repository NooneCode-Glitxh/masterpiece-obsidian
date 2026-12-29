---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/BlockReference/Examples/BlockComponents/minecraftBlock_loot.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Block Components Documentation - minecraft:loot

Specifies the path to the loot table that determines what items are dropped when the block is destroyed. The path is relative to the behavior pack's root folder (e.g., 'loot_tables/blocks/my_block.json'). Path string is limited to 256 characters. If this component is omitted, the block drops itself.

## Alternate Simple Representations

This item can also be represented as a `String`.


## Samples

#### Block Fabricator


```json
"minecraft:loot": "loot_tables/mikeamm/gray_wave/fabricator.loot.json"
```

#### Block Gray Ore


```json
"minecraft:loot": "loot_tables/mikeamm/gray_wave/gray_ore.loot.json"
```

#### Block Orange Ore


```json
"minecraft:loot": "loot_tables/blocks/orange_ore.json"
```

#### Apple Block


```json
"minecraft:loot": "loot_tables/blocks/apple_block.json"
```
