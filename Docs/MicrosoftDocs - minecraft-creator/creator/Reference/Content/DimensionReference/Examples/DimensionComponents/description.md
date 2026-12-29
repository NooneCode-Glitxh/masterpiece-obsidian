---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/DimensionReference/Examples/DimensionComponents/description.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Dimensions Documentation - minecraft:description

Declares the unique identifier for a custom dimension that players can travel to. The identifier must use namespace:name format (like 'mypack:custom_dimension') and is used by commands, portals, and scripts to reference this dimension. Every custom dimension requires a description with a valid identifier.


## Dimension Description Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| identifier | *not set* | String | The namespaced identifier for the custom dimension. | 