---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/CameraFadeOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CameraFadeOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/CameraFadeOptions.md).

Used to initiate a full-screen color fade.

## Properties

### **fadeColor**
`fadeColor?: RGB;`

Fade color to use.

Type: [*RGB*](RGB.md)

### **fadeTime**
`fadeTime?: CameraFadeTimeOptions;`

Time in seconds for the fade-in, hold, and fade-out seconds.

Type: [*CameraFadeTimeOptions*](CameraFadeTimeOptions.md)
