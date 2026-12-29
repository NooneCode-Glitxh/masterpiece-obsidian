---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ClientSystemInfo.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ClientSystemInfo Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ClientSystemInfo.md).

## Extends
- [*SystemInfo*](SystemInfo.md)

Contains the device information for a client instance.

## Properties

### **maxRenderDistance**
`read-only maxRenderDistance: number;`

The max render distance for the device in chunks.

Type: *number*

### **platformType**
`read-only platformType: PlatformType;`

The platform type of the device.

Type: [*PlatformType*](PlatformType.md)
