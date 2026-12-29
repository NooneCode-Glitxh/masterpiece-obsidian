---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/MolangReference/Examples/MolangConcepts/QueryFunctions/query_cooldown_time_remaining.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Molang Documentation - minecraft:query_cooldown_time_remaining

Returns the cooldown time remaining in seconds for specified cooldown type or the item held or worn by the specified equipment slot name (and if required second numerical slot id), otherwise returns 0. Uses the same name and id that the replaceitem command takes when querying entities, and also accepts 'main_hand' and 'off_hand'. Returns highest cooldown if no parameters are supplied.

> [!Note]
> Available without an experimental toggle starting in 1.20.60.

> [!Note]
> This item requires a format version of at least 1.20.60.
