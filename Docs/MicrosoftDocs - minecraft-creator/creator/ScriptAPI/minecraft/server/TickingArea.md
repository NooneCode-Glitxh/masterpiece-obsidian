---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/TickingArea.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TickingArea Interface

A context which provides information about a specific ticking area.

## Properties

### **boundingBox**
`boundingBox: BlockBoundingBox;`

The box which contains all the ticking blocks in the ticking area.

Type: [*BlockBoundingBox*](BlockBoundingBox.md)

### **chunkCount**
`chunkCount: number;`

The number of chunks that the ticking area contains.

Type: *number*

### **dimension**
`dimension: Dimension;`

The dimension the ticking area is located.

Type: [*Dimension*](Dimension.md)

### **identifier**
`identifier: string;`

The unique identifier of the ticking area.

Type: *string*

### **isFullyLoaded**
`isFullyLoaded: boolean;`

Will be true if all the ticking areas chunks are loaded in ticking and false otherwise.

Type: *boolean*
