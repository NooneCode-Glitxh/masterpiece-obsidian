---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/LobbyMemberUpdateSummary.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Class LobbyMemberUpdateSummary

A collection of hints about an update which has been successfully applied to the lobby on behalf of a member.

```csharp
public class LobbyMemberUpdateSummary
```

## Public Members

| name | description |
| --- | --- |
| [ConnectionStatusUpdated](LobbyMemberUpdateSummary/ConnectionStatusUpdated.md) { get; } | A flag indicating whether the member's connection status has updated. |
| [Member](LobbyMemberUpdateSummary/Member.md) { get; } | The member which performed the update |
| [UpdatedMemberPropertyKeys](LobbyMemberUpdateSummary/UpdatedMemberPropertyKeys.md) { get; } | The member properties which have been updated for `member`. |

## See Also

* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)
