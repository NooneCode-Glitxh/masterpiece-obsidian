---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/unity-party-api-reference/classes/playfablocalplayer/properties/playfabunityischatcontrolavailable.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# IsChatControlAvailable

Gets the indication whether any public API that relies on a chat control associated with this player can be safely used. Player's chat control becomes available after the user creates or joins a party.

```csharp
public bool PlayFabLocalPlayer.IsChatControlAvailable { get; }
```

## Property Value

IsChatControlAvailable

[bool]()