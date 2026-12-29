---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyMembershipLock.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyMembershipLock

Values representing the state of the lobby's membership lock.

```csharp
public enum LobbyMembershipLock : uint
```

## Values

| name | value | description |
| --- | --- | --- |
| Unlocked | `0` | Lobby membership is unlocked. New members will not be prevented from joining. |
| Locked | `1` | Lobby membership is locked. New members will be prevented from joining. |

## See Also

* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)
