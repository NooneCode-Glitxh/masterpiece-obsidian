---
type: guide
from: "Facepunch/sbox-docs"
source: "https://github.com/Facepunch/sbox-docs/blob/HEAD/docs/gameplay/navigation/navmesh-areas/index.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# NavMesh Areas

NavMesh Areas can affect NavMesh generation and agent behavior/pathing.
 ![](./images/navmesh-areas-2.png)The NavMeshArea component is used to define the location, shape and type of an area.

![](./images/navmesh-areas-1.png)

You can also specify the Area for a link component.

![](./images/navmesh-areas.png)The NavMeshAreaDefinition resource is used to define properties of the Area.

# Limitations

* Currently there is a limit of 24 NavMeshAreaDefinition, but you can assign them to as many Area Components as you like
* **Static** areas are basically free.
* **Moving** areas are a bit more expensive, but you should be able to have at least a couple of dozens of them.
