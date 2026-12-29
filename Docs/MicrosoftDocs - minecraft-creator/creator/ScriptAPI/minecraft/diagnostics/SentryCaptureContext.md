---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/diagnostics/SentryCaptureContext.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# SentryCaptureContext Interface

Context relating to a captured exception that should be sent to Sentry.

## Properties

### **extraData**
`extraData?: Record<string, boolean | number | string>;`

Additional data that should be sent with the exception.

Type: Record<*string*, *boolean* | *number* | *string*>

### **level**
`level?: SentryEventLevel;`

The indicated level of severity of the captured exception.

Type: [*SentryEventLevel*](SentryEventLevel.md)

### **tags**
`tags?: Record<string, string>;`

Additional tags that should be sent with the exception.

Type: Record<*string*, *string*>
