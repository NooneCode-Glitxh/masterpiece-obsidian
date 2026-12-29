---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/MusicOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# MusicOptions Interface

Additional configuration options for [*@minecraft/server.World.playMusic*](../../../scriptapi/minecraft/server/World.md#playmusic)/[*@minecraft/server.World.queueMusic*](../../../scriptapi/minecraft/server/World.md#queuemusic) methods.

## Properties

### **fade**
`fade?: number;`

Specifies a fade overlap for music at the end of play.

Type: *number*

### **loop**
`loop?: boolean;`

If set to true, this music track will play repeatedly.

Type: *boolean*

### **volume**
`volume?: number;`

Relative volume level of the music.

Type: *number*
