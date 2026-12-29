---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PlayFabMultiplayer/FindLobbies.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PlayFabMultiplayer.FindLobbies

## Method (1 of 2)

Search for lobbies on behalf of the local user.

```csharp
public static void FindLobbies(PFEntityKey searchingEntity, 
    LobbySearchConfiguration searchConfiguration)
```

| parameter | description |
| --- | --- |
| searchingEntity | The PlayFab entity performing the search. |
| searchConfiguration | The configuration used to filter and sort the searched lobbies. |

## Remarks (1 of 2)

This is an asynchronous operation. Upon successful completion, the title will be provided a [`OnLobbyFindLobbiesCompleted`](OnLobbyFindLobbiesCompleted.md) with the with the `OnLobbyFindLobbiesCompleted result` field set to [`Success`](../LobbyError/Success.md). Upon a failed completion, the title will be provided a Upon a failed completion, the title will be provided a [`OnLobbyFindLobbiesCompleted`](OnLobbyFindLobbiesCompleted.md) with the `OnLobbyFindLobbiesCompleted result` field set to a failed error code.

---

## Method (2 of 2)

Search for lobbies on behalf of the local user.

```csharp
public static void FindLobbies(PlayFabAuthenticationContext searchingEntity, 
    LobbySearchConfiguration searchConfiguration)
```

| parameter | description |
| --- | --- |
| searchingEntity | The PlayFab entity performing the search. |
| searchConfiguration | The configuration used to filter and sort the searched lobbies. |

## Remarks (2 of 2)

This is an asynchronous operation. Upon successful completion, the title will be provided a [`OnLobbyFindLobbiesCompleted`](OnLobbyFindLobbiesCompleted.md) with the with the `OnLobbyFindLobbiesCompleted result` field set to [`Success`](../LobbyError/Success.md). Upon a failed completion, the title will be provided a Upon a failed completion, the title will be provided a [`OnLobbyFindLobbiesCompleted`](OnLobbyFindLobbiesCompleted.md) with the `OnLobbyFindLobbiesCompleted result` field set to a failed error code.

## See Also

* class [PFEntityKey](../PFEntityKey.md)
* class [LobbySearchConfiguration](../LobbySearchConfiguration.md)
* class [PlayFabMultiplayer](../PlayFabMultiplayer.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)
