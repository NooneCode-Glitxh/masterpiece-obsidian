---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ManifestReference/0_0_dropdownsetting.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Pack Manifest Documentation - minecraft:0_0_dropdownsetting


## 3.0.0.DropdownSetting Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| default | *not set* | String |  | 
| name | *not set* | String |  | 
| options | *not set* | Array of [Options](#3.0.0.dropdownoption) items |  | 
| text | *not set* | String |  | 
| type | *not set* | [Type](#type-choices) choices |  | 

### 3.0.0.DropdownOption
A single option within a dropdown setting. Contains a unique identifier used by scripts and localized display text shown to players. Options are presented in the order defined.


#### 3.0.0.DropdownOption Properties

**JSON path:** `options`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| name | *not set* | String |  | 
| text | *not set* | String |  | 

### Type choices

|Value       |Title |Description |
|:-----------|:-----|:-----------|
| dropdown | Dropdown | |
| label | Label | |
| slider | Slider | |
| toggle | Toggle | |