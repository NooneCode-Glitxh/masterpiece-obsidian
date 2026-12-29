---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/SoundDefinitionMusicInfo.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SoundDefinitionMusicInfo Interface

Music metadata declared on a sound definition. Each field is optional and is undefined when the sound definition does not declare a value for it.

## Properties

### **artist**
`artist?: string;`

Artist declared for this sound. Undefined when no artist was declared.

Type: *string*

### **genres**
`genres?: string[];`

Genres declared for this sound. Undefined when no genres were declared.

Type: *string*[]

### **moods**
`moods?: string[];`

Moods declared for this sound. Undefined when no moods were declared.

Type: *string*[]

### **title**
`title?: string;`

Title declared for this sound. Undefined when no title was declared.

Type: *string*
