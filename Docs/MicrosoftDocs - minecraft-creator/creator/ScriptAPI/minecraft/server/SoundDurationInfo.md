---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/SoundDurationInfo.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SoundDurationInfo Class

Provides duration and playback information for a sound whose definition declares a duration.

## Properties

### **duration**
`read-only duration: number;`

Gets the total duration of the sound in seconds.

Type: *number*

### **isActive**
`read-only isActive: boolean;`

Gets whether the sound is still being tracked.

Type: *boolean*

## Methods
- [getPlaybackPosition](#getplaybackposition)

### **getPlaybackPosition**
`
getPlaybackPosition(): number
`

Returns the current playback position within the sound, in seconds, measured from the beginning of the sound.

**Returns** *number* - Current playback position in seconds, measured from the beginning of the sound.
  
Notes:
- This function can't be called in restricted-execution mode.
