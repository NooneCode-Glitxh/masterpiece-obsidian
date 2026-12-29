---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/unity-party-api-reference/enums/partyunityplayfabmultiplayermanagererrortype.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PlayFabMultiplayerManagerErrorType

The types of errors `PlayFabMultiplayerManager` can raise.

## Syntax

```csharp
public enum PlayFabMultiplayerManagerErrorType
{
    Unknown,
    Error,
    NetworkCreateError,
    NetworkJoinError,
    NetworkLeaveError
}
```

### Constants

| **Constant** | **Description** |
| --- | --- |
| **Unknown** | The type of error is unknown. |
| **Error** | The error is a generic error. |
| **NetworkCreateError** | The error is related to creating a network. |
| **NetworkJoinError** | The error is related to joining a network. |
| **NetworkLeaveError** | The error is related to leaving a network. |