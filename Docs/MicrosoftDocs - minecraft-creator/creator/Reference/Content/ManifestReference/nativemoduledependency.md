---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ManifestReference/nativemoduledependency.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Pack Manifest Documentation - minecraft:nativemoduledependency

Declares a dependency on a built-in Script API module such as '@minecraft/server', '@minecraft/server-ui', or '@minecraft/server-gametest'. The version string determines which API surface is available to your scripts.


## 3.0.0.NativeModuleDependency Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| module_name | *not set* | String |  | 
| optional | false | Boolean true/false |  | 
| version | *not set* | Object |  | 