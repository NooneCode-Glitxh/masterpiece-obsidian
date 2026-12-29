---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PlayFabMultiplayer.OnErrorEventHandler.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PlayFabMultiplayer.OnErrorEventHandler delegate

Handler for when there is an error calling another API to be used for debugging purposes.

```csharp
public delegate void OnErrorEventHandler(PlayFabMultiplayerErrorArgs args);
```

| parameter | description |
| --- | --- |
| args | The error args containing the error message and error code |

## See Also

* class [PlayFabMultiplayerErrorArgs](PlayFabMultiplayerErrorArgs.md)
* class [PlayFabMultiplayer](./PlayFabMultiplayer.md)
* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)

