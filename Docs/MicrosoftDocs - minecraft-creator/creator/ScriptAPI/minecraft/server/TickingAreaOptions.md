---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/TickingAreaOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TickingAreaOptions Interface

Options to create a ticking area using the [*@minecraft/server.TickingAreaManager*](../../../scriptapi/minecraft/server/TickingAreaManager.md).

## Properties

### **dimension**
`dimension: Dimension;`

The dimension the ticking area will be in.

Type: [*Dimension*](Dimension.md)

### **from**
`from: Vector3;`

Corner block location of the bounding box.

Type: [*Vector3*](Vector3.md)

### **to**
`to: Vector3;`

Opposite corner block location of the bounding box.

Type: [*Vector3*](Vector3.md)
