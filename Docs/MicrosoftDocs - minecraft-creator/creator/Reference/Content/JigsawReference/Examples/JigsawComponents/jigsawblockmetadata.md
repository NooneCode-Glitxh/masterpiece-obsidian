---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/JigsawReference/Examples/JigsawComponents/jigsawblockmetadata.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Jigsaw Structures Documentation - minecraft:jigsawblockmetadata

JigsawBlockMetadata.


## JigsawBlockMetadata Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| block | *not set* | String | The serialization Id of the Jigsaw block before generation. | 
| final_block | *not set* | String | The serialization Id to replace the starting Jigsaw block with. | 
| joint_type | *not set* | String | The type of Jigsaw joint made with 'target'. | 
| name | *not set* | String | The name identifier referenced by the 'target' field of another Jigsaw block. | 
| placement_priority | *not set* | Integer number | The priority used during target block placement. | 
| pool | *not set* | String | The structure template pool containing possible structures to generate. | 
| pos | *not set* | Object | The Jigsaw block position. | 
| selection_priority | *not set* | Integer number | The priority used during target block selection. | 
| target | *not set* | String | The name identifier of the Jigsaw block to target within the generated structure. | 