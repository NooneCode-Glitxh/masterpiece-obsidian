---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3d10/d3d10-d3dmatrix.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# D3DMATRIX structure

A 4x4 row-major matrix.

## Syntax


```C++
typedef struct D3DMATRIX {
  float m[4][4];
} D3DMATRIX, *LPD3DMATRIX;
```



## Members

<dl> <dt>

**m\[4\]\[4\]**
</dt> <dd>

Type: **float**

</dd> <dd>

The 4x4 row-major matrix.

</dd> </dl>

## Requirements



| Requirement | Value |
|-------------------|-----------------------------------------------------------------------------------------|
| Header<br/> | <dl> <dt>D3DX10Math.h</dt> </dl> |



## See also

<dl> <dt>

[D3DX Structures](d3d10-graphics-reference-d3dx10-structures.md)
</dt> </dl>

 

 




