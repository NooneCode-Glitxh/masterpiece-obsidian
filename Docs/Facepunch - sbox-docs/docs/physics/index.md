---
type: guide
from: "Facepunch/sbox-docs"
source: "https://github.com/Facepunch/sbox-docs/blob/HEAD/docs/physics/index.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Physics

Add a collider to a [GameObject](/scene/gameobject.md) to define its shape. Add a `Rigidbody` to let gravity and collisions move it. Use joints to constrain movement between bodies.

[Your First Project](/getting-started/first-project.md) shows how to apply an impulse to a cube when you press a button.

## In This Section

- 🎯 [Tracing](/physics/tracing.md) - Raycasting and shape traces (ray, sphere, box) with collision rules and tag filtering
- 🚪 [Triggers](/physics/triggers.md) - Detect when objects enter or exit a volume, without blocking movement
- 🚪 [Physics Events](/physics/physics-events.md) - Hook into the physics step with `PrePhysicsStep` and `PostPhysicsStep`

## Related

- [Player Controller](/scene/components/reference/player-controller.md) - Physics-based character controller component
- [Terrain Materials](/gameplay/terrain/terrain-materials.md) - Physics surface properties for terrain
