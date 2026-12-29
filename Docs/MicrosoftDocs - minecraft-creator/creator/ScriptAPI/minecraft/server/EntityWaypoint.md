---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/EntityWaypoint.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EntityWaypoint Class

## Extends
- [*Waypoint*](Waypoint.md)

## Classes that extend EntityWaypoint
- [*PlayerWaypoint*](PlayerWaypoint.md)

Waypoint that tracks an entity's position. The waypoint automatically updates as the entity moves and becomes invalid when the entity is removed.

## Properties

### **entity**
`read-only entity: Entity;`

The entity being tracked by this waypoint.

Type: [*Entity*](Entity.md)

Notes:
  - This property can throw errors when used.
    - Throws [*InvalidWaypointError*](InvalidWaypointError.md), [*InvalidWaypointTextureSelectorError*](InvalidWaypointTextureSelectorError.md)

### **entityRules**
`read-only entityRules: EntityVisibilityRules;`

The visibility rules that control when the waypoint is shown based on the entity's state (e.g., sneaking, invisible, dead).

Type: [*EntityVisibilityRules*](EntityVisibilityRules.md)

Notes:
  - This property can throw errors when used.
    - Throws [*InvalidWaypointError*](InvalidWaypointError.md), [*InvalidWaypointTextureSelectorError*](InvalidWaypointTextureSelectorError.md)

## Methods
- [constructor](#constructor)

### **constructor**
`
new EntityWaypoint(entity: Entity, textureSelector: WaypointTextureSelector, entityRules: EntityVisibilityRules, color?: RGB)
`

#### **Parameters**
- **entity**: [*Entity*](Entity.md)
- **textureSelector**: [*WaypointTextureSelector*](WaypointTextureSelector.md)
- **entityRules**: [*EntityVisibilityRules*](EntityVisibilityRules.md)
- **color**?: [*RGB*](RGB.md) = `null`

**Returns** [*EntityWaypoint*](EntityWaypoint.md)
  
Notes:
- This function can throw errors.
  - Throws [*InvalidWaypointTextureSelectorError*](InvalidWaypointTextureSelectorError.md)
