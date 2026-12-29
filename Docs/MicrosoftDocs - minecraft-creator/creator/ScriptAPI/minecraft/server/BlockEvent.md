---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/BlockEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BlockEvent Class

## Classes that extend BlockEvent
- [*BlockComponentEntityFallOnEvent*](BlockComponentEntityFallOnEvent.md)
- [*BlockComponentOnPlaceEvent*](BlockComponentOnPlaceEvent.md)
- [*BlockComponentPlayerBreakEvent*](BlockComponentPlayerBreakEvent.md)
- [*BlockComponentPlayerInteractEvent*](BlockComponentPlayerInteractEvent.md)
- [*BlockComponentPlayerPlaceBeforeEvent*](BlockComponentPlayerPlaceBeforeEvent.md)
- [*BlockComponentRandomTickEvent*](BlockComponentRandomTickEvent.md)
- [*BlockComponentRedstoneUpdateEvent*](BlockComponentRedstoneUpdateEvent.md)
- [*BlockComponentStepOffEvent*](BlockComponentStepOffEvent.md)
- [*BlockComponentStepOnEvent*](BlockComponentStepOnEvent.md)
- [*BlockComponentTickEvent*](BlockComponentTickEvent.md)
- [*BlockExplodeAfterEvent*](BlockExplodeAfterEvent.md)
- [*ButtonPushAfterEvent*](ButtonPushAfterEvent.md)
- [*LeverActionAfterEvent*](LeverActionAfterEvent.md)
- [*PistonActivateAfterEvent*](PistonActivateAfterEvent.md)
- [*PlayerBreakBlockAfterEvent*](PlayerBreakBlockAfterEvent.md)
- [*PlayerBreakBlockBeforeEvent*](PlayerBreakBlockBeforeEvent.md)
- [*PlayerPlaceBlockAfterEvent*](PlayerPlaceBlockAfterEvent.md)
- [*PressurePlatePopAfterEvent*](PressurePlatePopAfterEvent.md)
- [*PressurePlatePushAfterEvent*](PressurePlatePushAfterEvent.md)
- [*TargetBlockHitAfterEvent*](TargetBlockHitAfterEvent.md)
- [*TripWireTripAfterEvent*](TripWireTripAfterEvent.md)
- [*BlockComponentBlockBreakEvent*](BlockComponentBlockBreakEvent.md)
- [*BlockComponentBlockStateChangeEvent*](BlockComponentBlockStateChangeEvent.md)
- [*BlockComponentEntityEvent*](BlockComponentEntityEvent.md)
- [*BlockContainerClosedAfterEvent*](BlockContainerClosedAfterEvent.md)
- [*BlockContainerOpenedAfterEvent*](BlockContainerOpenedAfterEvent.md)
- [*PlayerCancelBreakingBlockAfterEvent*](PlayerCancelBreakingBlockAfterEvent.md)
- [*PlayerStartBreakingBlockAfterEvent*](PlayerStartBreakingBlockAfterEvent.md)
- [*BlockComponentNamedTickEvent*](BlockComponentNamedTickEvent.md)
- [*BlockComponentNeighborChangedAfterEvent*](BlockComponentNeighborChangedAfterEvent.md)
- [*PlayerPlaceBlockBeforeEvent*](PlayerPlaceBlockBeforeEvent.md)

Contains information regarding an event that impacts a specific block.

## Properties

### **block**
`read-only block: Block;`

Block currently in the world at the location of this event.

Type: [*Block*](Block.md)

### **dimension**
`read-only dimension: Dimension;`

Dimension that contains the block that is the subject of this event.

Type: [*Dimension*](Dimension.md)
