---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WorldSoundOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WorldSoundOptions Interface

Contains additional options for a playSound occurrence.

## Properties

### **isBroadcast**
`isBroadcast?: boolean;`

Type: *boolean*

### **loopCount**
`loopCount?: number;`

Number of additional times to repeat the sound after the initial play. `0` (the default) plays the sound once, `-1` loops it forever, and a positive integer `N` plays the sound `N + 1` times in total. For example, `loopCount: 1` plays the sound twice. The loop count is fixed when the sound starts and cannot be changed afterward. When using `-1`, see `SoundInstance` for handle lifetime requirements.

Type: *number*

### **pitch**
`pitch?: number;`

Pitch of the sound played.

Type: *number*

### **volume**
`volume?: number;`

Relative volume and space by which this sound is heard.

Type: *number*
