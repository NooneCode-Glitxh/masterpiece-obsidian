---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PortalActivateAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PortalActivateAfterEvent Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

Contains information about a successfully activated portal, including its type, dimension, location, and initiating player (when known).

## Properties

### **dimension**
`read-only dimension: Dimension;`

The dimension in which the portal was activated, not its destination dimension.

Type: [*Dimension*](Dimension.md)

### **location**
`read-only location: Vector3;`

The coordinates of the position where the portal was activated.

Type: [*Vector3*](Vector3.md)

### **player**
`read-only player?: Player;`

The player who directly activated the portal using an item, if known. Undefined without a known initiating player. Nearby players are not used for attribution.

Type: [*Player*](Player.md)

### **portalType**
`read-only portalType: PortalType;`

The type of portal that was activated.

Type: [*PortalType*](PortalType.md)
