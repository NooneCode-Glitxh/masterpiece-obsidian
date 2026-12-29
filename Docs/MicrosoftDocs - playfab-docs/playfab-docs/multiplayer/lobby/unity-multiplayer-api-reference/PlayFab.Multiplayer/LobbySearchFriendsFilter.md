---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbySearchFriendsFilter.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Class LobbySearchFriendsFilter

The filter structure used to limit lobby search results to only those lobbies owned by the player's friends.

```csharp
public class LobbySearchFriendsFilter
```

## Public Members

| name | description |
| --- | --- |
| [IncludeFacebookFriends](LobbySearchFriendsFilter/IncludeFacebookFriends.md) { get; set; } | A flag which includes the player's Facebook friends list if their PlayFab account is linked to their Facebook account. |
| [IncludeSteamFriends](LobbySearchFriendsFilter/IncludeSteamFriends.md) { get; set; } | A flag which includes the player's Steam friends list if their PlayFab account is linked to their Steam account. |
| [IncludeXboxFriendsToken](LobbySearchFriendsFilter/IncludeXboxFriendsToken.md) { get; set; } | An Xbox Live token that, when provided, includes the player's Xbox Live friends list if their PlayFab account is linked to their Xbox Live account. |

## Remarks

Regardless of which external friend lists are included when constructing this filter, friends from the PlayFab friends list will always be included.

## See Also

* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)
