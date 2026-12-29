---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3d10/d3d10-graphics-reference-resource-interfaces.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Resource Interfaces (Direct3D 10 Graphics)

Direct3D 10 defines a number of interfaces for the two basic types of resources: [buffers](d3d10-graphics-programming-guide-resources-types.md) and textures.



| Interfaces                                           | Description                                          |
|------------------------------------------------------|------------------------------------------------------|
| [**ID3D10Buffer Interface**](/windows/desktop/api/D3D10/nn-d3d10-id3d10buffer)       | Accesses buffer data.                                |
| [**ID3D10Resource Interface**](/windows/desktop/api/D3D10/nn-d3d10-id3d10resource)   | Base class for a resource.                           |
| [**ID3D10Texture1D Interface**](/windows/desktop/api/D3D10/nn-d3d10-id3d10texture1d) | Accesses data in a 1D texture or a 1D texture array. |
| [**ID3D10Texture2D Interface**](/windows/desktop/api/D3D10/nn-d3d10-id3d10texture2d) | Accesses data in a 2D texture or a 2D texture array  |
| [**ID3D10Texture3D Interface**](/windows/desktop/api/D3D10/nn-d3d10-id3d10texture3d) | Accesses data in a 3D texture or a 3D texture array. |



 

An application uses a view to bind a resource to a [pipeline stage](d3d10-graphics-programming-guide-pipeline-stages.md). The [view](d3d10-graphics-programming-guide-resources-access-views.md) defines how the resource can be accessed during rendering. The API contains these view interfaces.



| Interfaces                                                               | Description                                                                                                  |
|--------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| [**ID3D10DepthStencilView Interface**](/windows/desktop/api/D3D10/nn-d3d10-id3d10depthstencilview)       | Accesses data in a [depth-stencil](../direct3d11/d3d10-graphics-programming-guide-output-merger-stage.md) texture. |
| [**ID3D10RenderTargetView Interface**](/windows/desktop/api/D3D10/nn-d3d10-id3d10rendertargetview)       | Accesses data in a [render target](d3d10-graphics-programming-guide-resources-creating-textures.md).        |
| [**ID3D10ShaderResourceView Interface**](/windows/desktop/api/d3d10/nn-d3d10-id3d10shaderresourceview)   | Accesses data in a shader-resource in Direct3D 10.0.                                                         |
| [**ID3D10ShaderResourceView1 Interface**](/windows/desktop/api/d3d10_1/nn-d3d10_1-id3d10shaderresourceview1) | Accesses data in a shader-resource in Direct3D 10.1.                                                         |
| [**ID3D10View Interface**](/windows/desktop/api/D3D10/nn-d3d10-id3d10view)                               | Base class for a view.                                                                                       |



 

## Related topics

<dl> <dt>

[Resource Reference](d3d10-graphics-reference-resource.md)
</dt> </dl>

 

 
