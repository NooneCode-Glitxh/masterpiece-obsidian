---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ManifestReference/dependency.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Pack Manifest Documentation - minecraft:dependency

Declares that this pack requires another pack or native module to function. Dependencies can reference other add-ons by UUID/version or native Script API modules like '@minecraft/server'. Minecraft ensures dependencies are loaded first.


## 3.0.0.Dependency Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| module_name | *not set* | String |  | 
| uuid | *not set* | Object |  | 
| version (Version) | *not set* | [Version](#version) item |  | 
| version (as String) | *not set* | String |  | 

### Version

#### Version Properties

**JSON path:** `version`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| buildMeta | *not set* | String |  | 
| major | *not set* | Integer number |  | 
| minor | *not set* | Integer number |  | 
| patch | *not set* | Integer number |  | 
| preRelease | *not set* | String |  | 