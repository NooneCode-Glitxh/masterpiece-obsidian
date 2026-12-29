---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-net/HttpRequestLimitExceededError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# HttpRequestLimitExceededError Class

## Extends
- *Error*

An error thrown when the maximum number of concurrent HTTP requests has been reached.

## Properties

### **inFlightRequests**
`read-only inFlightRequests: number;`

Number of requests already in flight when rejected.

Type: *number*

Notes:
  - This property can be read in early-execution mode.

### **maxConcurrentRequests**
`read-only maxConcurrentRequests: number;`

Configured maximum concurrent HTTP requests.

Type: *number*

Notes:
  - This property can be read in early-execution mode.
