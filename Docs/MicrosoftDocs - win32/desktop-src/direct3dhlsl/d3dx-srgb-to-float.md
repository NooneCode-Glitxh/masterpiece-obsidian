---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3dhlsl/d3dx-srgb-to-float.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# D3DX\_SRGB\_to\_FLOAT function

Converts an SRGB value to FLOAT.

## Syntax

``` syntax
FLOAT D3DX_SRGB_to_FLOAT(
   UINT val
);
```

## Parameters

<dl> <dt>

*val* 
</dt> <dd>

SRGB value to convert.

</dd> </dl>

## Return value

The converted SRGB value.

## Requirements



| Requirement | Value |
|-------------------|--------------------------------------------------------------------------------------------------------|
| Header<br/> | <dl> <dt>D3DX\_DXGIFormatConvert.inl</dt> </dl> |



## See also

<dl> <dt>

[Functions](format-conversion-functions.md)
</dt> <dt>

[Unpacking and Packing DXGI\_FORMAT for In-Place Image Editing](dx-graphics-hlsl-unpacking-packing-dxgi-format.md)
</dt> </dl>

 

 





