---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/MolangReference/Examples/MolangConcepts/QueryFunctions/query_spellcolor.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Molang Documentation - minecraft:query_spellcolor

Returns a struct representing the entity spell color for the specified entity. The struct contains '.r' '.g' '.b' and '.a' members, each 0.0 to 1.0. If no actor is specified, each member value will be 0.0. Generally applies to evoker spell particles.
