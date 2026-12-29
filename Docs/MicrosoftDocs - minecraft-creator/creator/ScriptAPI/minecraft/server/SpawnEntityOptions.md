---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/SpawnEntityOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SpawnEntityOptions Interface

Contains additional options for spawning an Entity.

## Properties

### **initialPersistence**
`initialPersistence?: boolean;`

Optional boolean which determines if this entity should persist in the game world. Persistence prevents the entity from automatically despawning.

Type: *boolean*

### **initialRotation**
`initialRotation?: number;`

Optional initial rotation, in degrees, to set on the entity when it spawns.

Type: *number*

### **spawnEvent**
`spawnEvent?: string;`

Optional spawn event to send to the entity after it is spawned.

Type: *string*
