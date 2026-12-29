---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3d10/id3dx10mesh-getflags.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# ID3DX10Mesh::GetFlags method

Access the mesh's creation flags.

## Syntax


```C++
UINT GetFlags();
```



## Parameters

This method has no parameters.

## Return value

Type: **[**UINT**](../winprog/windows-data-types.md)**

The creation flags passed into the *options* parameter of [**D3DX10CreateMesh**](d3d10-d3dx10createmesh.md) when the mesh was created. See [**D3DX10\_MESH**](d3dx10-mesh.md).

## Requirements



| Requirement | Value |
|--------------------|---------------------------------------------------------------------------------------|
| Header<br/>  | <dl> <dt>D3DX10.h</dt> </dl>   |
| Library<br/> | <dl> <dt>D3DX10.lib</dt> </dl> |



## See also

<dl> <dt>

[ID3DX10Mesh](id3dx10mesh.md)
</dt> <dt>

[D3DX Interfaces](d3d10-graphics-reference-d3dx10-interfaces.md)
</dt> </dl>

 

 
