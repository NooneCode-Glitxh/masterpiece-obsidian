---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ManifestReference/togglesetting.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Pack Manifest Documentation - minecraft:togglesetting

A boolean on/off setting that appears in the pack's world settings UI. Players can toggle features like 'Enable Hard Mode' or 'Show Tutorials' before entering a world. Scripts can read these values at runtime.


## 3.0.0.ToggleSetting Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| default | *not set* | Boolean true/false |  | 
| name | *not set* | String |  | 
| text | *not set* | String |  | 
| type | *not set* | [Type](#type-choices) choices |  | 

### Type choices

|Value       |Title |Description |
|:-----------|:-----|:-----------|
| dropdown | Dropdown | |
| label | Label | |
| slider | Slider | |
| toggle | Toggle | |