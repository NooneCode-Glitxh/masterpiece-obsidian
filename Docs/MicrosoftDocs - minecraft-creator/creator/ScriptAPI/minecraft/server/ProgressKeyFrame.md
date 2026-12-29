---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ProgressKeyFrame.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ProgressKeyFrame Interface

Key frame that holds the progress of the camera animation.

## Properties

### **alpha**
`alpha: number;`

Value to denote how far along the curve the camera will be. Values are [0.0, 1.0] inclusive.

Type: *number*

### **easingFunc**
`easingFunc?: EasingType;`

The optional easing type that the frame will use for position.

Type: [*EasingType*](EasingType.md)

### **timeSeconds**
`timeSeconds: number;`

Time value that the camera will be at the given alpha.

Type: *number*
