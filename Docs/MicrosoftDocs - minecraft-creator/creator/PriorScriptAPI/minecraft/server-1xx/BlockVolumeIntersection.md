---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/BlockVolumeIntersection.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockVolumeIntersection Enumeration (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/BlockVolumeIntersection.md).

Description of the resulting intersection test on two BlockVolume objects

## Constants
### **Disjoint**
`Disjoint = 0`

Volume B has no intersection points with Volume A
### **Contains**
`Contains = 1`

Volume B resides completely inside Volume A
### **Intersects**
`Intersects = 2`

Volume B partially intersects Volume A
