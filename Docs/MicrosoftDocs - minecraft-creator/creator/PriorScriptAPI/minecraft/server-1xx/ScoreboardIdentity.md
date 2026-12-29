---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ScoreboardIdentity.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ScoreboardIdentity Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ScoreboardIdentity.md).

Contains an identity of the scoreboard item.

## Properties

### **displayName**
`read-only displayName: string;`

Returns the player-visible name of this identity.

Type: *string*

### **id**
`read-only id: number;`

Identifier of the scoreboard identity.

Type: *number*

### **type**
`read-only type: ScoreboardIdentityType;`

Type of the scoreboard identity.

Type: [*ScoreboardIdentityType*](ScoreboardIdentityType.md)

## Methods
- [getEntity](#getentity)
- [isValid](#isvalid)

### **getEntity**
`
getEntity(): Entity | undefined
`

If the scoreboard identity is an entity or player, returns the entity that this scoreboard item corresponds to.

**Returns** [*Entity*](Entity.md) | *undefined*
  
Notes:
- This function can throw errors.

### **isValid**
`
isValid(): boolean
`

Returns true if the ScoreboardIdentity reference is still valid.

**Returns** *boolean*

> [!CAUTION]
> This function is deprecated and will be removed in 2.0.0.
