---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CameraReference/Examples/CameraDefinitions/cameraaimassistpresetdefinition.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Camera Documentation - minecraft:cameraaimassistpresetdefinition

CameraAimAssistPresetDefinition.

> [!Note]
> This item requires a format version of at least 1.21.70.


## CameraAimAssistPresetDefinition Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| default_item_settings | *not set* | String | Optional. Default Aim-Assist Category used for Items not found in 'item_settings'. | 
| exclusion_list | *not set* | Array of objects | Optional. List of block/entity identifiers to exclude from aim assist targeting. | 
| hand_settings | *not set* | String | Optional. Aim-assist Category used for an empty hand. | 
| identifier | *not set* | String | Namespaced identifier for Camera Aim-Assist preset. Namespace and name must be separated by a ':'. | 
| item_settings | *not set* | Object | Optional. Map of Item identifiers to Aim-Assist Category names found in the specified 'categories'. | 
| liquid_targeting_list | *not set* | Array of objects | Optional. List of item identifiers that will target liquid blocks with aim-assist when being held. | 