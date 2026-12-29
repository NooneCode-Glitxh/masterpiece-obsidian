---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3d10/d3d10-rect.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# D3D10\_RECT

D3D10\_RECT is declared as follows:

``` syntax
typedef RECT D3D10_RECT;
```

For more information about this GDI rectangle structure, see [RECT](/previous-versions//ms536136(v=vs.85)).

## Remarks

This structure is used for scissor rectangles by [**ID3D10Device::RSGetScissorRects**](/windows/desktop/api/D3D10/nf-d3d10-id3d10device-rsgetscissorrects) and [**ID3D10Device::RSSetScissorRects**](/windows/desktop/api/D3D10/nf-d3d10-id3d10device-rssetscissorrects).

## Requirements



| Requirement | Value |
|--------------------|--------------------------------------------------------------------------------------|
| Header<br/>  | <dl> <dt>D3D10.h</dt> </dl>   |
| Library<br/> | <dl> <dt>D3D10.lib</dt> </dl> |



## See also

<dl> <dt>

[Core Structures](d3d10-graphics-reference-d3d10-core-structures.md)
</dt> </dl>

 

 
