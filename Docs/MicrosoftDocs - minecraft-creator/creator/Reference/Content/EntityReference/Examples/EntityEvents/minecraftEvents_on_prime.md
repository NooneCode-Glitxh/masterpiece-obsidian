---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityEvents/minecraftEvents_on_prime.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:on_prime

`minecraft:on_prime` triggers an event calls on an entity when the entity is set to explode.

## Example

```json
"minecraft:on_prime":{
}
```

## Vanilla entities examples

### tnt_minecart

```json
 "minecraft:on_prime": {
        "remove": {
          "component_groups": [
            "minecraft:inactive"
          ]
        },
        "add": {
          "component_groups": [
            "minecraft:primed_tnt"
          ]
        }
      }
```

## Vanilla entities using `minecraft:on_prime`

- [tnt_minecart](../../../../Source/VanillaBehaviorPack_Snippets/entities/tnt_minecart.md)
