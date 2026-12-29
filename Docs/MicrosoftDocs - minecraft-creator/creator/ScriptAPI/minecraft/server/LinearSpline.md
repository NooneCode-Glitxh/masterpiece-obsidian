---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/LinearSpline.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LinearSpline Class

A spline that linearly interpolates between points.

## Properties

### **controlPoints**
`controlPoints: Vector3[];`

Control points for the Linear spline.

Type: [*Vector3*](Vector3.md)[]

Notes:
  - This property can't be edited in restricted-execution mode.

## Methods
- [constructor](#constructor)

### **constructor**
`
new LinearSpline()
`

**Returns** [*LinearSpline*](LinearSpline.md)
