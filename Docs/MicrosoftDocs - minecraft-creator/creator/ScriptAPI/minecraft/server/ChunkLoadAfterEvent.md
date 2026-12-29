---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/ChunkLoadAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ChunkLoadAfterEvent Class

> [!CAUTION]
> This class is still in pre-release.  Its signature may change or it may be removed in future releases.

An event that is fired when a chunk on the server has both finished loading and has begun ticking. This event does not report client-side generated chunks. It shares the same chunk lifetime as [*@minecraft/server.Dimension.isChunkLoaded*](../../../scriptapi/minecraft/server/Dimension.md#ischunkloaded).

## Properties

### **chunkX**
`read-only chunkX: number;`

The chunk's X coordinate. Always an integer and to get in block coordinates multiply by 16.

Type: *number*

### **chunkZ**
`read-only chunkZ: number;`

The chunk's Z coordinate. Always an integer and to get in block coordinates multiply by 16.

Type: *number*

### **dimension**
`read-only dimension: Dimension;`

The dimension in which the server chunk loaded.

Type: [*Dimension*](Dimension.md)
