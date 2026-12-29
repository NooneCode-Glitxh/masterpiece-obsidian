---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/EntityBaseMovementComponent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityBaseMovementComponent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/EntityBaseMovementComponent.md).

## Extends
- [*EntityComponent*](EntityComponent.md)

## Classes that extend EntityBaseMovementComponent
- [*EntityMovementAmphibiousComponent*](EntityMovementAmphibiousComponent.md)
- [*EntityMovementBasicComponent*](EntityMovementBasicComponent.md)
- [*EntityMovementFlyComponent*](EntityMovementFlyComponent.md)
- [*EntityMovementGenericComponent*](EntityMovementGenericComponent.md)
- [*EntityMovementHoverComponent*](EntityMovementHoverComponent.md)
- [*EntityMovementJumpComponent*](EntityMovementJumpComponent.md)
- [*EntityMovementSkipComponent*](EntityMovementSkipComponent.md)
- [*EntityMovementGlideComponent*](EntityMovementGlideComponent.md)
- [*EntityMovementSwayComponent*](EntityMovementSwayComponent.md)

Base class for a family of entity movement events.

## Properties

### **maxTurn**
`read-only maxTurn: number;`

Maximum turn rate for this movement modality of the mob.

Type: *number*

Notes:
  - This property can throw errors when used.
