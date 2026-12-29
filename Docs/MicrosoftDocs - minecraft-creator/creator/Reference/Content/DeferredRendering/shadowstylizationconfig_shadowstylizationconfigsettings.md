---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/DeferredRendering/shadowstylizationconfig_shadowstylizationconfigsettings.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Deferred Rendering Documentation - minecraft:shadowstylizationconfig_shadowstylizationconfigsettings

Struct ShadowStylizationConfig ShadowStylizationConfigSettings Client Deferred Rendering.


## Shadow settings Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| format_version | *not set* | String | format_version | 
| minecraft:shadow_settings | *not set* | [Shadow Settings](#shadow-settings) item | minecraft:shadow_settings | 

### Shadow Settings
ShadowStylizationConfig ShadowStylizationConfigSettings ShadowStylizationSettings.


#### ShadowStylizationConfig ShadowStylizationConfigSettings ShadowStylizationSettings Properties

**JSON path:** `minecraft:shadow_settings`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| shadow_style | *not set* | String | enum ShadowStylizationConfig_ShadowStylizationConfigSettings_ShadowStylizationSettings_ShadowStyle | 
| texel_size | *not set* | Integer number | texel_size Value must be >= 1. Value must be <= 1024. | 