---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/SoundDefinition.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SoundDefinition Class

Static metadata about a sound declared in a sound_definitions.json file.

## Properties

### **durationInfo**
`read-only durationInfo?: SoundDefinitionDurationInfo;`

Duration metadata declared for this sound. Undefined when the sound definition does not specify a duration.

Type: [*SoundDefinitionDurationInfo*](SoundDefinitionDurationInfo.md)

### **musicInfo**
`read-only musicInfo?: SoundDefinitionMusicInfo;`

Music metadata declared for this sound. Undefined when the sound definition does not specify a music_info block.

Type: [*SoundDefinitionMusicInfo*](SoundDefinitionMusicInfo.md)

### **soundEventId**
`read-only soundEventId: string;`

Identifier of the sound event this definition declares, in the form 'namespace:name'.

Type: *string*

### **tags**
`read-only tags?: Record<string, string[]>;`

Tag metadata declared for this sound, as a record mapping each tag name to its declared values. A tag declared with a single string value is exposed as a single-element array. Undefined when the sound definition does not specify any tags.

Type: Record<*string*, *string*[]>
