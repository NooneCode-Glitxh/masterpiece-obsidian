---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/unity-party-api-reference/enums/partyunitydeliveryoption.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# DeliveryOption

The type of delivery guarantee for a message.

## Syntax

```csharp
public enum DeliveryOption
{
    BestEffort,
    Guaranteed
}
```

## Constants

| **Constant** | **Description** |
| --- | --- |
| **BestEffort** | The message is sent without reliability or sequential guarantees. |
| **Guaranteed** | The message is guaranteed to arrive and in the correct order. |
