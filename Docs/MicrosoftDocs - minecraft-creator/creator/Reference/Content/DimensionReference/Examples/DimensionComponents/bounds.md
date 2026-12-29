---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/DimensionReference/Examples/DimensionComponents/bounds.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Dimensions Documentation - minecraft:bounds

Defines the minimum and maximum vertical bounds for a dimension.


## Dimension Bounds Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| max | *not set* | Integer number | The maximum Y coordinate of the custom dimension. Defaults to 0 if this component is omitted. Value must be >= -512. Value must be <= 512. | 
| min | *not set* | Integer number | The minimum Y coordinate of the custom dimension. Defaults to 0 if this component is omitted. Value must be >= -512. Value must be <= 512. | 