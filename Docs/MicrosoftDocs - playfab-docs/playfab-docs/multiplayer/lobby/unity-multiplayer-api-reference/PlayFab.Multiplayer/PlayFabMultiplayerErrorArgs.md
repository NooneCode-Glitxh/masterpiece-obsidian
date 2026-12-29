---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PlayFabMultiplayerErrorArgs.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Class PlayFabMultiplayerErrorArgs

An event argument class representing a PFMultiplayer error.

```csharp
public class PlayFabMultiplayerErrorArgs : EventArgs
```

## Public Members

| name | description |
| --- | --- |
| [Code](PlayFabMultiplayerErrorArgs/Code.md) { get; protected set; } | Gets the error code indicating the result of the operation. |
| [Message](PlayFabMultiplayerErrorArgs/Message.md) { get; protected set; } | Gets a call-specific error message with debug information. This message is not localized as it is meant to be used for debugging only. |

## See Also

* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)
