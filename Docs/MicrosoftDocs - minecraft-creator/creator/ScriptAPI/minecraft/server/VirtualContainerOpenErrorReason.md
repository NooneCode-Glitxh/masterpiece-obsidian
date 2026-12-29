---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/VirtualContainerOpenErrorReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# VirtualContainerOpenErrorReason Enumeration

> [!CAUTION]
> This enum is still in pre-release.  Its signature may change or it may be removed in future releases.

Reasons that the [*@minecraft/server.VirtualContainerOpenError*](../../../scriptapi/minecraft/server/minecraft-server.md#virtualcontaineropenerror) was thrown.

## Constants
### **ContainerScreenOpen**
`ContainerScreenOpen = "ContainerScreenOpen"`

The player already has a container screen open, such as their inventory, a chest or another virtual container. Try again after they close it.
### **PlayerDead**
`PlayerDead = "PlayerDead"`

The player is dead. Try again after they respawn.
### **PlayerNotReady**
`PlayerNotReady = "PlayerNotReady"`

The player is still loading into the world, is changing dimension, or is standing in a portal. Try again on a later tick.
### **PlayerSleeping**
`PlayerSleeping = "PlayerSleeping"`

The player is sleeping. Try again after they wake up.
### **PlayerSpectating**
`PlayerSpectating = "PlayerSpectating"`

The player is in spectator mode.
### **PreviousScreenClosing**
`PreviousScreenClosing = "PreviousScreenClosing"`

The player's previous container screen is still closing. Open the next container once the virtualContainerClose event for the previous one arrives, or try again on a later tick.
