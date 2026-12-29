---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/TickingAreaErrorReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TickingAreaErrorReason Enumeration

The reason that the [*@minecraft/server.TickingAreaError*](../../../scriptapi/minecraft/server/minecraft-server.md#tickingareaerror) was thrown.

## Constants
### **IdentifierAlreadyExists**
`IdentifierAlreadyExists = "IdentifierAlreadyExists"`

Added a ticking area with an identifier that already exists.
### **OverChunkLimit**
`OverChunkLimit = "OverChunkLimit"`

 Adding this ticking area pushed the ticking areas over the limit specified by [*@minecraft/server.TickingAreaManager.maxChunkCount*](../../../scriptapi/minecraft/server/TickingAreaManager.md#maxchunkcount).
### **SideLengthExceeded**
`SideLengthExceeded = "SideLengthExceeded"`

Exceeded the 255 chunk limit for the length or width of the ticking area.
### **UnknownIdentifier**
`UnknownIdentifier = "UnknownIdentifier"`

Tried to remove ticking area with identifier not registered in the [*@minecraft/server.TickingAreaManager*](../../../scriptapi/minecraft/server/TickingAreaManager.md).
