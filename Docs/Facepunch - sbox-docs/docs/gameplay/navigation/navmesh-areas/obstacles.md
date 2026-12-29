---
type: guide
from: "Facepunch/sbox-docs"
source: "https://github.com/Facepunch/sbox-docs/blob/HEAD/docs/gameplay/navigation/navmesh-areas/obstacles.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Obstacles

Areas can be used to block off certain areas of the NavMesh both in editor and at runtime. This will completely omit an area from navmesh generation.

Obstacles can be created by creating a NavMesh Area Component, enabling the `IsBlocker` flag.



![](./images/obstacles.png)


## Examples


![NavMesh obstacle blocking demo](./images/obstacle-example.mp4)

![NavMesh obstacle runtime demo](./images/obstacle-example-2.mp4)
