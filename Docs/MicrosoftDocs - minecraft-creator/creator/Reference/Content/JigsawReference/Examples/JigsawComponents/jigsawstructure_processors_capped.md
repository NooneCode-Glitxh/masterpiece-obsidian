---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/JigsawReference/Examples/JigsawComponents/jigsawstructure_processors_capped.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Jigsaw Structures Documentation - minecraft:jigsawstructure_processors_capped

Processor that wraps a processor and caps the number of times the delegated processor can be applied.


## JigsawStructure Processors Capped Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| delegate | *not set* | Object | The processor that will be executed. | 
| limit | *not set* | Object | The maximum number of times that this delegate can be applied. | 
| processor_type | *not set* | String | Processors Type | 