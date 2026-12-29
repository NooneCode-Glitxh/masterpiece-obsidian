---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ScoreboardIdentityType.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ScoreboardIdentityType Enumeration (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ScoreboardIdentityType.md).

Contains objectives and participants for the scoreboard.

## Constants
### **Entity**
`Entity = "Entity"`

This scoreboard participant is tied to an entity.
### **FakePlayer**
`FakePlayer = "FakePlayer"`

This scoreboard participant is tied to a pseudo player entity - typically this is used to store scores as data or as abstract progress.
### **Player**
`Player = "Player"`

This scoreboard participant is tied to a player.
