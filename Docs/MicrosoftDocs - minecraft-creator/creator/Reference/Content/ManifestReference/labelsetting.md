---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ManifestReference/labelsetting.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Pack Manifest Documentation - minecraft:labelsetting

A read-only text label in the pack's world settings UI. Use labels to display instructions, section headers, or explanatory text between interactive settings. Labels don't have values—they're purely informational.


## 3.0.0.LabelSetting Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| text | *not set* | String |  | 
| type | *not set* | [Type](#type-choices) choices |  | 

### Type choices

|Value       |Title |Description |
|:-----------|:-----|:-----------|
| dropdown | Dropdown | |
| label | Label | |
| slider | Slider | |
| toggle | Toggle | |