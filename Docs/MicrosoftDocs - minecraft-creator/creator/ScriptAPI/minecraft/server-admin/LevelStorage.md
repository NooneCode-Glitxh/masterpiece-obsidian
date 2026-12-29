---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-admin/LevelStorage.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LevelStorage Class

Controls how the server saves to disk. Only available on dedicated server.

## Methods
- [saveHold](#savehold)
- [saveQuery](#savequery)
- [saveResume](#saveresume)

### **saveHold**
`
saveHold(): Promise<void>
`

Disables the server writing to the world files and begins creating a snapshot.

**Returns** Promise&lt;*void*&gt;
  
Notes:
- This function can't be called in restricted-execution mode.

### **saveQuery**
`
saveQuery(): Promise<LevelStorageQuerySnapshotFile[]>
`

Returns the path and size of every file in the current snapshot if a snapshot is being taken.

**Returns** Promise&lt;[*LevelStorageQuerySnapshotFile*](LevelStorageQuerySnapshotFile.md)[]&gt;
  
Notes:
- This function can't be called in restricted-execution mode.

### **saveResume**
`
saveResume(): Promise<void>
`

Re-enables server writing world state to files and removes snapshot.

**Returns** Promise&lt;*void*&gt;
  
Notes:
- This function can't be called in restricted-execution mode.
