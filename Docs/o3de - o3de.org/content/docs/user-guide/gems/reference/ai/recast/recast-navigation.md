---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/gems/reference/ai/recast/recast-navigation.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

The Recast Navigation Gem provides support for building navigation meshes and calculating walkable paths within those navigation meshes. It includes `Detour`, which provides pathfinding capabilities and `DetourCrowd`, which provides crowd simulation capabilities. It uses open source library [Recast Navigation](https://github.com/recastnavigation/recastnavigation).

An example of its use can be found in AutomatedTesting project in Navigation Sample level.

This Gem includes the following features:
* Select an area to build a navigation mesh from PhysX colliders
* Create a navigation mesh
* Configure navigation mesh parameters
* Find paths between entities or positions within a navigation mesh
* Manage crowds of agents with collision avoidance and steering behaviors
* Visualize the navigation mesh

For more information, see [Using Recast Navigation Gem](/docs/user-guide/interactivity/navigation-and-pathfinding/recast-navigation).
