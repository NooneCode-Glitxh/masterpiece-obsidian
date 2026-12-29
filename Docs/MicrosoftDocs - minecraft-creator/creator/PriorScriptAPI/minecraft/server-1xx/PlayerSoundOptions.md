---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/PlayerSoundOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerSoundOptions Interface (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/PlayerSoundOptions.md).

Additional options for how a sound plays for a player.

## Properties

### **location**
`location?: Vector3;`

Location of the sound; if not specified, the sound is played near a player.

Type: [*Vector3*](Vector3.md)

### **pitch**
`pitch?: number;`

Optional pitch of the sound.

Type: *number*

### **volume**
`volume?: number;`

Optional volume of the sound.

Type: *number*
