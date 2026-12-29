---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/unity-party-api-reference/classes/playfabmultiplayermanager/methods/partyunitysendchatmessagetoallplayers.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# SendChatMessageToAllPlayers

Broadcasts a text message to all players. This API sends a message such that it is guaranteed to arrive and in sequential order.

## Syntax

```csharp
public void PlayFabMultiplayerManager.Get().SendChatMessageToAllPlayers(string message);
```

### Parameters

**message** string

The contents of the chat message.

## Remarks

```csharp
PlayFabMultiplayerManager playFabMultiplayerManager = PlayFabMultiplayerManager.Get();
playFabMultiplayerManager.SendChatMessageToAllPlayers("Hello");
```

## Return value

None.
