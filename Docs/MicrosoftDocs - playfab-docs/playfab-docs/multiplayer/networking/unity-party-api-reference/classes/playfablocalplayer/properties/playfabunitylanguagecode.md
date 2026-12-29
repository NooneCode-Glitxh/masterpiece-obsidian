---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/unity-party-api-reference/classes/playfablocalplayer/properties/playfabunitylanguagecode.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# LanguageCode

Gets or sets the language code for the player.

Currently, setting the language will only have effect before creating or joining a Party network.

```csharp
public string PlayFabLocalPlayer.LanguageCode { get; set; }
```

## Property Value

LanguageCode

[string](/dotnet/api/system.string?view=netcore-3.1&preserve-view=true)

The BCP 47 language code associated with the player.
