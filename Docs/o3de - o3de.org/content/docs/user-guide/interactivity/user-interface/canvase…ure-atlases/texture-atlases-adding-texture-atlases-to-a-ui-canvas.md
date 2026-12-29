---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/interactivity/user-interface/canvases/texture-atlases/texture-atlases-adding-texture-atlases-to-a-ui-canvas.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

You can use the **UI Editor** to add texture atlases to a UI canvas.

To add texture atlas references to a UI canvas, do the following:

1. Ensure that no elements are selected in the UI Editor and that the **Properties** pane displays the properties for **UI Canvas**.

1. Under **Editor settings**, note the **Texture atlases** property. The **Texture atlases** property lists the texture atlases that the UI canvas loads.

    ![The Texture atlases property in the UI Editor.](/images/user-guide/interactivity/user-interface/canvases/texture-atlases/ui-editor-texture-atlases-1.png)

1. Click {{< icon "add.svg" >}} and {{< icon "delete.svg" >}} to add and remove texture atlas elements. One child element is required for each texture atlas.

1. Click {{< icon "browse-edit-select-files.svg" >}} on a **Texture atlases** child element, and then choose a texture atlas from the file explorer to add to the UI canvas.
