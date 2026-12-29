---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/ProjectileHitBlockAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# ProjectileHitBlockAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/ProjectileHitBlockAfterEvent.md).

Contains information related to a projectile hitting a block.

## Properties

### **dimension**
`read-only dimension: Dimension;`

Dimension where this projectile hit took place.

Type: [*Dimension*](Dimension.md)

### **hitVector**
`read-only hitVector: Vector3;`

Direction vector of the projectile as it hit a block.

Type: [*Vector3*](Vector3.md)

### **location**
`read-only location: Vector3;`

Location where the projectile hit occurred.

Type: [*Vector3*](Vector3.md)

### **projectile**
`read-only projectile: Entity;`

Entity for the projectile that hit a block.

Type: [*Entity*](Entity.md)

### **source**
`read-only source?: Entity;`

Optional source entity that fired the projectile.

Type: [*Entity*](Entity.md)

## Methods
- [getBlockHit](#getblockhit)

### **getBlockHit**
`
getBlockHit(): BlockHitInformation
`

Contains additional information about the block that was hit by the projectile.

**Returns** [*BlockHitInformation*](BlockHitInformation.md)
  
Notes:
- This function can't be called in restricted-execution mode.
