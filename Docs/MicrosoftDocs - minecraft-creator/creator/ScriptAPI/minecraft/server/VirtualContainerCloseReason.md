---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/VirtualContainerCloseReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# VirtualContainerCloseReason Enumeration

> [!CAUTION]
> This enum is still in pre-release.  Its signature may change or it may be removed in future releases.

Why a player's virtual container screen closed.

## Constants
### **PlayerClosed**
`PlayerClosed = "PlayerClosed"`

The player closed the screen, or their device failed to show it.
### **PlayerDied**
`PlayerDied = "PlayerDied"`

The player died while the screen was open.
### **PlayerLeft**
`PlayerLeft = "PlayerLeft"`

The player left the game while the screen was open.
### **PlayerSpectating**
`PlayerSpectating = "PlayerSpectating"`

The player switched to spectator mode while the screen was open.
### **ServerClosed**
`ServerClosed = "ServerClosed"`

The screen was closed by the server, for example by VirtualContainer.close, or because the player changed dimension.
### **UserBusy**
`UserBusy = "UserBusy"`

The player's device did not show the screen because the player was busy, for example with another menu, or was not ready to show it. The screen was never shown; try opening it again later.
