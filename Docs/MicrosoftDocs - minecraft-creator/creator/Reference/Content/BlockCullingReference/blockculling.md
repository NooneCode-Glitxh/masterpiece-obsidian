---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/BlockCullingReference/blockculling.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Block Culling Documentation - minecraft:blockculling

BlockCulling.

> [!Note]
> Data-driven block culling rules were added in 1.20.60 to improve custom block performance and provide more control over per-face rendering.

> [!Note]
> This item requires a format version of at least 1.20.60.


## BlockCulling Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| format_version | *not set* | String | format_version | 
| minecraft:block_culling_rules | *not set* | [Block Culling Rules](#block-culling-rules) item | minecraft:block_culling_rules | 

### Block Culling Rules
Block Culling Rules.


#### Block Culling Rules Properties

**JSON path:** `minecraft:block_culling_rules`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| description | *not set* | [Description](#description) item | description | 
| rules | *not set* | Array of objects | rules | 

#### Description
Description.


##### Description Properties

**JSON path:** `minecraft:block_culling_rules > description`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| identifier | *not set* | String | identifier | 