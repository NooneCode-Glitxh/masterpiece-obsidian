---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/CameraShakeOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# CameraShakeOptions Interface

Options for applying a camera shake effect to a player's camera via `Camera.addShake`. Each call to `addShake` queues a new independent shake event for the specified `type`; positional and rotational shakes are tracked in separate queues and run concurrently. The rendered intensity at any moment is the sum of all active events' intensities for that type, capped at `4.0`. Events expire naturally when their `duration` elapses.

## Properties

### **duration**
`duration: number;`

How long this shake event lasts, in seconds. Must be a positive value.

Type: *number*

### **intensity**
`intensity: number;`

The intensity of this shake event. Must be a positive value with a maximum of `4.0`. Multiple active events of the same `type` are summed, capped at `4.0`.

Type: *number*

### **type**
`type: CameraShakeType;`

The type of camera shake to apply. Positional and rotational shakes maintain separate event queues and are applied concurrently, so adding a shake of each type does not cause them to interfere with one another.

Type: [*CameraShakeType*](CameraShakeType.md)
