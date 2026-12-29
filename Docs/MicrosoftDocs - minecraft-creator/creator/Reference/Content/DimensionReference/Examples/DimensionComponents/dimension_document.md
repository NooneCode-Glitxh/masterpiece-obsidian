---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/DimensionReference/Examples/DimensionComponents/dimension_document.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Dimensions Documentation - minecraft:dimension_document

A Minecraft Bedrock Edition dimension definition document. Dimensions define custom world spaces with configurable bounds and world generation settings. Custom dimensions can have their own terrain generation, height limits, and properties.


## Dimension Document Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| format_version | *not set* | Version | The format version of this dimension file. Use '1.20.0' or later. | 
| minecraft:dimension_type | *not set* | [Dimension Type](#dimension-type) item | The dimension type definition containing description and components. | 

### Dimension Type

#### Dimension Type Definition Properties

**JSON path:** `minecraft:dimension_type`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| components | *not set* | Object | Components that define the dimension's properties. | 
| description | *not set* | [Description](#description) item | Contains the dimension's unique identifier. | 

#### Description

##### Dimension Description Properties

**JSON path:** `minecraft:dimension_type > description`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| identifier | *not set* | Boolean true/false | The unique identifier for this dimension, e.g., 'custom:my_dimension'. | 