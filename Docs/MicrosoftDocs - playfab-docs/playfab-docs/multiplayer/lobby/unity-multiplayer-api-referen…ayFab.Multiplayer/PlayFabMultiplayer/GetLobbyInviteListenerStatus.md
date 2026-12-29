---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PlayFabMultiplayer/GetLobbyInviteListenerStatus.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# PlayFabMultiplayer.GetLobbyInviteListenerStatus

## Method (1 of 2)

Retrieve the status of the entity's invite listener.

```csharp
public static LobbyInviteListenerStatus GetLobbyInviteListenerStatus(PFEntityKey listeningEntity)
```

| parameter | description |
| --- | --- |
| listeningEntity | The entity which is listening for invites. |

## Return Value (1 of 2)

The output status value.

## Remarks (1 of 2)

This value is used to understand the state of an entity's invite listener. If the invite listener encounters a fatal error, non-fatal error, or diagnostic change, the listener's status value will reflect it.

When the invite listener's status changes, a [`OnLobbyInviteListenerStatusChanged`](OnLobbyInviteListenerStatusChanged.md) struct will be provided by [`ProcessLobbyStateChanges`](ProcessLobbyStateChanges.md). This method can then be called to retrieve the latest status and act accordingly.

---

## Method (2 of 2)

Retrieve the status of the entity's invite listener.

```csharp
public static LobbyInviteListenerStatus GetLobbyInviteListenerStatus(
    PlayFabAuthenticationContext listeningEntity)
```

| parameter | description |
| --- | --- |
| listeningEntity | The entity which is listening for invites. |

## Return Value (2 of 2)

The output status value.

## Remarks (2 of 2)

This value is used to understand the state of an entity's invite listener. If the invite listener encounters a fatal error, non-fatal error, or diagnostic change, the listener's status value will reflect it.

When the invite listener's status changes, a [`OnLobbyInviteListenerStatusChanged`](OnLobbyInviteListenerStatusChanged.md) struct will be provided by [`ProcessLobbyStateChanges`](ProcessLobbyStateChanges.md). This method can then be called to retrieve the latest status and act accordingly.

## See Also

* enum [LobbyInviteListenerStatus](../LobbyInviteListenerStatus.md)
* class [PFEntityKey](../PFEntityKey.md)
* class [PlayFabMultiplayer](../PlayFabMultiplayer.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

