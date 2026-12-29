---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/BlockReference/Examples/BlockComponents/minecraftBlock_display_name.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Block Components Documentation - minecraft:display_name

Specifies the language file key that maps to what text will be displayed when you hover over the block in your inventory and hotbar. If the string given can not be resolved as a loc string, the raw string given will be displayed. If this component is omitted, the name of the block will be used as the display name.

> [!Note]
> This item requires a format version of at least 1.19.60.

## Alternate Simple Representations

This item can also be represented as a `String`.


## Samples

#### Block White Sand


```json
"minecraft:display_name": "White Sand"
```

#### Luckyblock


```json
"minecraft:display_name": "Lucky Block"
```
