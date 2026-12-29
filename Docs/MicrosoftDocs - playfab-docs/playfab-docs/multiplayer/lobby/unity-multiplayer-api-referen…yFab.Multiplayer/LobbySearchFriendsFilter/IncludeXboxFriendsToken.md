---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbySearchFriendsFilter/IncludeXboxFriendsToken.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LobbySearchFriendsFilter.IncludeXboxFriendsToken property

An Xbox Live token that, when provided, includes the player's Xbox Live friends list if their PlayFab account is linked to their Xbox Live account.

```csharp
public string IncludeXboxFriendsToken { get; set; }
```

## Remarks

To retrieve this token, make a POST request to "https://playfabapi.com" with an empty request body using one of the GetTokenAndSignature APIs provided by Xbox Live.

GetTokenAndSignature APIs are provided natively as part of the Microsoft Game Core Development Kit (GDK). On all other platforms, these APIs are provided via the Xbox Authentication Library API (XAL).

## See Also

* class [LobbySearchFriendsFilter](../LobbySearchFriendsFilter.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)
