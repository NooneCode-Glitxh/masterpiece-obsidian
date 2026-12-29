---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/JigsawReference/Examples/JigsawComponents/jigsawstructure_processors_blockignore.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Jigsaw Structures Documentation - minecraft:jigsawstructure_processors_blockignore

Specifies block types in the template that should be ignored by other processors.


## JigsawStructure Processors BlockIgnore Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| blocks | *not set* | Array of objects | List of blocks evaluated on all blocks of a Structure Template. If a block is matched in the provided list the block will be ignored for processing. | 
| processor_type | *not set* | String | Processors Type | 