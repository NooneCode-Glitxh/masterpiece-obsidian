---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyDataUpdate/MembershipLock.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbyDataUpdate.MembershipLock property

An optional update to the membership lock on this lobby.

```csharp
public LobbyMembershipLock? MembershipLock { get; set; }
```

## Remarks

This value can only be updated by the current lobby owner.

## See Also

* enum [LobbyMembershipLock](../LobbyMembershipLock.md)
* class [LobbyDataUpdate](../LobbyDataUpdate.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

