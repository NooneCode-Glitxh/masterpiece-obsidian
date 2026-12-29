---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/FeaturesReference/Examples/Features/feature_rule_conditions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Feature Documentation - minecraft:feature_rule_conditions

Feature Rule Conditions.


## Feature Rule Conditions Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| minecraft:biome_filter | *not set* | Object | List of filter tests to determine which biomes this rule will attach to. | 
| placement_pass | *not set* | String | When the feature should be placed relative to others. Earlier passes in the list are guaranteed to occur before later passes. Order is not guaranteed within each pass. | 