---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/MolangReference/Examples/MolangConcepts/QueryFunctions/query_equipped_item_all_tags.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Molang Documentation - minecraft:query_equipped_item_all_tags

Takes an equipment slot name (see the replaceitem command, or 'main_hand' and 'off_hand') followed by any tag you want to check for in the form of 'tag_name' and returns 1 if all of the tags are on that equipped item, 0 otherwise.


## Samples

#### Example


```json
"query.equipped_item_any_tag('slot.weapon.mainhand', 'minecraft:is_shovel')"
```
