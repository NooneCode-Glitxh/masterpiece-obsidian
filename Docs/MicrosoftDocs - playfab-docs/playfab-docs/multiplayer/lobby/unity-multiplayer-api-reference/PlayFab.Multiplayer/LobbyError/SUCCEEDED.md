---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyError/SUCCEEDED.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyError.SUCCEEDED method

Generic test for success on any status value (non-negative numbers indicate success).

```csharp
public static bool SUCCEEDED(int error)
```

| parameter | description |
| --- | --- |
| error | Error code of an operation |

## Return Value

True for success on any status value, false othwerwise.

## See Also

* class [LobbyError](../LobbyError.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

