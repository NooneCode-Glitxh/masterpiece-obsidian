---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3d11/tiled-resource-cross-process-and-device-sharing.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Tiled resource cross process and device sharing

Tile pools can be shared with other processes just like traditional resources. Tiled resources that reference tile pools can't be shared across devices and processes. But separate processes can create their own tiled resources that map to tile pools that are shared between those tiled resources.

Shared tile pools can't be resized.

## In this section



| Topic                                                                                                                   | Description                                                                     |
|-------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| [Stencil formats not supported with tiled resources](stencil-formats-not-supported-with-tiled-resources.md)<br/> | Formats that contain stencil aren't supported with tiled resources. <br/> |



 

## Related topics

<dl> <dt>

[Creating tiled resources](creating-tiled-resources.md)
</dt> </dl>

 

 





