---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerDimensionChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerDimensionChangeAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerDimensionChangeAfterEvent.md).

Contains information related to changes to a player's dimension having been changed.

## Properties

### **fromDimension**
`read-only fromDimension: Dimension;`

The dimension the player is changing from.

Type: [*Dimension*](Dimension.md)

### **fromLocation**
`read-only fromLocation: Vector3;`

The location the player was at before changing dimensions.

Type: [*Vector3*](Vector3.md)

### **player**
`read-only player: Player;`

Handle to the player that is changing dimensions.

Type: [*Player*](Player.md)

### **toDimension**
`read-only toDimension: Dimension;`

The dimension that the player is changing to.

Type: [*Dimension*](Dimension.md)

### **toLocation**
`read-only toLocation: Vector3;`

The location the player will spawn to after changing dimensions.

Type: [*Vector3*](Vector3.md)
