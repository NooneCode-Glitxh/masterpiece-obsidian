---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CameraReference/Examples/CameraDefinitions/cameraaimassistcategorypriorities.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Camera Documentation - minecraft:cameraaimassistcategorypriorities

CameraAimAssistCategoryPriorities.

> [!Note]
> This item requires a format version of at least 1.21.70.


## CameraAimAssistCategoryPriorities Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| block_default | *not set* | Integer number | Optional. Default Aim-Assist targeting priority used for Blocks not found in 'blocks'. | 
| blocks | *not set* | Object | Optional. Map of Block identifiers to Aim-Assist targeting priority. Larger numbers have greater priority. | 
| entities | *not set* | Object | Optional. Map of Entity identifiers to Aim-Assist targeting priority. Larger numbers have greater priority. | 
| entity_default | *not set* | Integer number | Optional. Default Aim-Assist targeting priority used for Entities not found in 'entities'. | 