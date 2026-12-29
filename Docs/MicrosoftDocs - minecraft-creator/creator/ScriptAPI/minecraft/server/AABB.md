---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/AABB.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# AABB Interface

Axis-aligned bounding box.

## Properties

### **center**
`center: Vector3;`

The centerpoint of the box.

Type: [*Vector3*](Vector3.md)

### **extent**
`extent: Vector3;`

Absolute distance from the centerpoint to the bounds of the box. Equivalent to half of the box's length, height and width. Will always be treated as positive.

Type: [*Vector3*](Vector3.md)
