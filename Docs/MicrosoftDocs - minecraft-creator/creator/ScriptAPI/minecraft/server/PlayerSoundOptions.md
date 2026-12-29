---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/PlayerSoundOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# PlayerSoundOptions Interface

Additional options for how a sound plays for a player.

## Properties

### **location**
`location?: Vector3;`

Location of the sound; if not specified, the sound is played near a player.

Type: [*Vector3*](Vector3.md)

### **loopCount**
`loopCount?: number;`

Number of additional times to repeat the sound after the initial play. `0` (the default) plays the sound once, `-1` loops it forever, and a positive integer `N` plays the sound `N + 1` times in total. For example, `loopCount: 1` plays the sound twice. The loop count is fixed when the sound starts and cannot be changed afterward. When using `-1`, see `SoundInstance` for handle lifetime requirements.

Type: *number*

### **pitch**
`pitch?: number;`

Optional pitch of the sound.

Type: *number*

### **volume**
`volume?: number;`

Optional volume of the sound.

Type: *number*
