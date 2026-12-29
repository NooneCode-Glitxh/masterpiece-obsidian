---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerDimensionChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerDimensionChangeAfterEvent Class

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

::: moniker range="=minecraft-bedrock-experimental"
### **source**
`read-only source: PlayerDimensionChangeSource;`

What caused the player to change dimensions, see [*@minecraft/server.PlayerDimensionChangeSource*](../../../scriptapi/minecraft/server/PlayerDimensionChangeSource.md).

Type: [*PlayerDimensionChangeSource*](PlayerDimensionChangeSource.md)

> [!CAUTION]
> This property is still in pre-release.  Its signature may change or it may be removed in future releases.
::: moniker-end

### **toDimension**
`read-only toDimension: Dimension;`

The dimension that the player is changing to.

Type: [*Dimension*](Dimension.md)

### **toLocation**
`read-only toLocation: Vector3;`

The location the player will spawn to after changing dimensions.

Type: [*Vector3*](Vector3.md)
