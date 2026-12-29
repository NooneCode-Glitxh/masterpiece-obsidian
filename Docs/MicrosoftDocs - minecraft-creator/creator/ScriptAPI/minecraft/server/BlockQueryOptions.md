---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockQueryOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockQueryOptions Interface

## Extends
- [*BlockFilter*](BlockFilter.md)

Options for querying blocks in a volume. Extends BlockFilter with additional sorting and limiting options based on distance from a location.

## Properties

### **closest**
`closest?: number;`

If specified, returns the closest N blocks to the location. Must be greater than 0. Cannot be used with farthest. Requires location to be set.

Type: *number*

### **farthest**
`farthest?: number;`

If specified, returns the farthest N blocks from the location. Must be greater than 0. Cannot be used with closest. Requires location to be set.

Type: *number*

### **location**
`location?: Vector3;`

Location used as the reference point for closest or farthest distance calculations. Required when closest or farthest is specified.

Type: [*Vector3*](Vector3.md)
