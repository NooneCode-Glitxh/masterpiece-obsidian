---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/CameraDefaultOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CameraDefaultOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module.

> [!CAUTION]
> This interface is deprecated and will be removed in 2.0.0.
> 
> Use Camera.setDefaultCamera instead to reset the cameras position and rotation in V2.0.

Options to reset the position and rotation of a camera to the values defined in the JSON.

## Properties

### **easeOptions**
`easeOptions: CameraEaseOptions;`

Sets a set of easing options for the camera.

Type: [*CameraEaseOptions*](CameraEaseOptions.md)

> [!CAUTION]
> This property is deprecated and will be removed in 2.0.0.
> 
> Use Camera.setDefaultCamera instead to reset the cameras position and rotation in V2.0.
