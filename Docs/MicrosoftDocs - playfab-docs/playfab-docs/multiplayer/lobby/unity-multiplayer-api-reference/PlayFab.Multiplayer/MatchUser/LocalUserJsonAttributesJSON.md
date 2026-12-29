---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/MatchUser/LocalUserJsonAttributesJSON.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# MatchUser.LocalUserJsonAttributesJSON property

The local user attributes as JSON string. There should be one attribute string for each local user. Each attribute string should either be an empty string or a serialized JSON object. For example, `{"player_color":"blue","player_role":"tank"}`.

```csharp
public string LocalUserJsonAttributesJSON { get; set; }
```

## See Also

* struct [MatchUser](../MatchUser.md)
* namespace [PlayFab.Multiplayer](../../PlayFabMultiplayerSDK.md)

