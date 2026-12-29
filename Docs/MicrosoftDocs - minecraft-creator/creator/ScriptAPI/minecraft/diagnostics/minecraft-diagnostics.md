---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/diagnostics/minecraft-diagnostics.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# `@minecraft/diagnostics` Module

Contains diagnostics functionality for discovering and diagnosing issues with content.

> [!CAUTION]
> This module is still in pre-release.  It may change or it may be removed in future releases.

## [Changelog](changelog.md)

## Manifest Details
```json
{
    "module_name": "@minecraft/diagnostics",
    "version": "1.0.0-beta.1.27.0-preview.22"
}
```
This is version 1.x.x of this module, which is the latest as of version 1.27.0-beta.22 of Minecraft.

## Available Versions
- `1.0.0-beta.1.27.0-preview.22`

## Enumerations
- [SentryEventLevel](SentryEventLevel.md)

## Classes
- [Sentry](Sentry.md)

## Interfaces
- [SentryCaptureContext](SentryCaptureContext.md)
- [SentryOptions](SentryOptions.md)

## Errors
- [SentryAlreadyInitializedError](SentryAlreadyInitializedError.md)
- [SentryUninitializedError](SentryUninitializedError.md)

## Objects
  
### **sentry**
`static read-only sentry: Sentry;`

A class that allows hooking up reporting to Sentry.  See https://sentry.io/ for more information.

Type: [*Sentry*](Sentry.md)

## Peer Dependencies
- [`@minecraft/common`](../../../scriptapi/minecraft/common/minecraft-common.md)
- [`@minecraft/server-admin`](../../../scriptapi/minecraft/server-admin/minecraft-server-admin.md)
