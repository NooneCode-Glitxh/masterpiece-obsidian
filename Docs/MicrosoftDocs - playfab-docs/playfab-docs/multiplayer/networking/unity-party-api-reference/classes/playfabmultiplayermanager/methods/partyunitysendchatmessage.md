---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/unity-party-api-reference/classes/playfabmultiplayermanager/methods/partyunitysendchatmessage.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# SendChatMessage

Sends a chat message to a specific list of players (recipients).

## Syntax

```csharp
public void PlayFabMultiplayerManager.Get().SendChatMessage(string message, IEnumerable<PlayFabPlayer> recipients, DeliveryOption TBD);
```

### Parameters

**message**  string

The contents of the chat message.

**recipients** IEnumerable\<PlayFabPlayer>

The recipients of the chat message.

**TBD** DeliveryOption

## Remarks

```csharp
PlayFabMultiplayerManager playFabMultiplayerManager = PlayFabMultiplayerManager.Get();
PlayFabMultiplayerManager.Get().SendChatMessage("Hello", targetPlayers, DeliveryOption.Guaranteed);
```

### Return value

None.
