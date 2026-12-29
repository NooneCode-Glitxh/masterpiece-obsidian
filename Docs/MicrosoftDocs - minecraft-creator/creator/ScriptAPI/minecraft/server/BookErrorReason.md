---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BookErrorReason.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BookErrorReason Enumeration

An enum of error reasons relating to using [*@minecraft/server.ItemBookComponent*](../../../scriptapi/minecraft/server/ItemBookComponent.md).

## Constants
### **ExceedsMaxPageLength**
`ExceedsMaxPageLength = "ExceedsMaxPageLength"`

The requested page content exceeds the max page length of 256.
### **ExceedsMaxPages**
`ExceedsMaxPages = "ExceedsMaxPages"`

The page could not be created as it would exceed the max page count of 50.
### **ExceedsTitleLength**
`ExceedsTitleLength = "ExceedsTitleLength"`

The title being signed exceeds the maximum title length of 16.
