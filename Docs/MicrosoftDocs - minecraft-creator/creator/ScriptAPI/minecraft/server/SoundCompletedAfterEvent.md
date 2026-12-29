---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/SoundCompletedAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SoundCompletedAfterEvent Class

Contains information about a sound thats declared duration elapsed.

## Properties

### **soundInstanceId**
`read-only soundInstanceId: string;`

Identifier of the sound instance that completed. Matches the `id` property of the `SoundInstance` returned when the sound was played.

Type: *string*
