---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/unity-party-api-reference/enums/partyunityaccessibilitymode.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# AccessibilityMode

Options that specify which accessibility settings are enabled.

## Syntax

```csharp
public enum AccessibilityMode
{
    None,
    PlatformDefault,
    Enabled
}
```

## Constants

| **Constant** | **Description** |
| --- | --- |
| **None** | No accessibility settings are enabled. |
| **PlatformDefault** | The accessibility settings are enabled based on the user and/or platform's settings. |
| **Enabled** | The accessibility settings are always enabled. |