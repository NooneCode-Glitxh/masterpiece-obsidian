---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/RotationKeyFrame.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# RotationKeyFrame Interface

Key frame that holds the rotation of the camera animation.

## Properties

### **easingFunc**
`easingFunc?: EasingType;`

The optional easing type that the frame will use for rotation.

Type: [*EasingType*](EasingType.md)

### **rotation**
`rotation: Vector3;`

Value of the rotation of the camera.

Type: [*Vector3*](Vector3.md)

### **timeSeconds**
`timeSeconds: number;`

Time value that the camera will be at the given rotation.

Type: *number*
