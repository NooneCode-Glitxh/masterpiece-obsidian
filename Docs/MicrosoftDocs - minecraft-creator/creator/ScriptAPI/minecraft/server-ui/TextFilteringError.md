---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-ui/TextFilteringError.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# TextFilteringError Enumeration

An enum representing the errors that can occur during text filtering. This is used to provide more context about the filtering process.

## Constants
### **DisabledByPlayer**
`DisabledByPlayer = "DisabledByPlayer"`

The text was not filtered because the player disabled text filtering in their settings.
### **TextProcessorServiceUnreachable**
`TextProcessorServiceUnreachable = "TextProcessorServiceUnreachable"`

The text was not filtered because the service is unreachable. This can occur if there are network issues or if the service is down for maintenance.
### **Unknown**
`Unknown = "Unknown"`

An unknown error occurred during text filtering. This can occur if there is an unexpected issue with the text filtering service or if the service returns an error that is not categorized under the other error types.
