---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/components/reference/destruction/blast-family-mesh-data.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---




With the **Blast Family Mesh Data** component, you can set the mesh and material assets for NVIDIA Blast entities. The **Blast Family Mesh Data** component is used with the **Blast Family** component. This topic describes the properties of the **Blast Family Mesh Data** component.

The **Blast Family Mesh Data** component is provided by the [NVIDIA Blast gem](/docs/user-guide/gems/reference/physics/nvidia/nvidia-blast/).

For information on using the **Blast Family Mesh Data** component see [Simulated destruction with NVIDIA Blast](/docs/user-guide/interactivity/physics/nvidia-blast/).

## Blast Family Mesh Data component properties 

![Properties of the Blast Family Mesh Data component](/images/user-guide/physx/blast/ui-blast-family-mesh-data-component.png)

**Show mesh assets**
When enabled, you can manually add mesh assets to this **Blast Family Mesh Data** component.
The **Show mesh assets** property exposes the **Mesh assets** list. Choose the **+** button to the right of **Mesh assets** to add a list entry. Choose the **Folder** button to select a mesh for the list entry.

**Material**
The material that supplies the visual appearance for the meshes in this **Blast Family Mesh Data** component.

**Blast Slice**
A blast slice for this **Blast Family Mesh Data** component. Blast slices are generated when blast assets are processed by the Python asset builder for NVIDIA Blast. A blast slice will automatically add the mesh assets and material to the **Blast Family Mesh Data** component.
