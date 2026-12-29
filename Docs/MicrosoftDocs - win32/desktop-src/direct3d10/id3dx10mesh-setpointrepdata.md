---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3d10/id3dx10mesh-setpointrepdata.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# ID3DX10Mesh::SetPointRepData method

Set the point rep data for the mesh.

## Syntax


```C++
HRESULT SetPointRepData(
  [in] const UINT *pPointReps
);
```



## Parameters

<dl> <dt>

*pPointReps* \[in\]
</dt> <dd>

Type: **const [**UINT**](../winprog/windows-data-types.md)\***

The point rep data to set.

</dd> </dl>

## Return value

Type: **[**HRESULT**](https://msdn.microsoft.com/library/Bb401631(v=MSDN.10).aspx)**

The return value is one of the values listed in [Direct3D 10 Return Codes](d3d10-graphics-reference-returnvalues.md).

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

 

 
