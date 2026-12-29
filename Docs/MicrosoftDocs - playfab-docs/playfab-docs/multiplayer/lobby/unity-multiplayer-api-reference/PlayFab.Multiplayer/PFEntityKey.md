---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/lobby/unity-multiplayer-api-reference/PlayFab.Multiplayer/PFEntityKey.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Class PFEntityKey

PFEntityKey data model. Combined entity type and ID structure which uniquely identifies a single entity.

```csharp
public class PFEntityKey
```

## Public Members

| name | description |
| --- | --- |
| [PFEntityKey](PFEntityKey/PFEntityKey.md)(…) | Initializes a new instance of the [`PFEntityKey`](./PFEntityKey.md) class. Pass in a PlayFabAuthenticationContext *authContext* returned by a PlayFab login method. (2 constructors) |
| [Id](PFEntityKey/Id.md) { get; set; } | Unique ID of the entity. |
| [Type](PFEntityKey/Type.md) { get; set; } | Entity type. See [Available built-in entity types](../../../../live-service-management/game-configuration/entities/available-built-in-entity-types.md). |

## Remarks

For more information about entities, see [Entities]()/data/entities/.

## See Also

* namespace [PlayFab.Multiplayer](../PlayFabMultiplayerSDK.md)
