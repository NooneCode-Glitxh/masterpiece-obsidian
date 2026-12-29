---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3d10/d3d10-d3dxcpuoptimizations.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# D3DXCpuOptimizations function

Enables or disables CPU optimizations.

## Syntax


```C++
D3DX_CPU_OPTIMIZATION D3DXCpuOptimizations(
  _In_ BOOL Enable
);
```



## Parameters

<dl> <dt>

*Enable* \[in\]
</dt> <dd>

Type: **[**BOOL**](../winprog/windows-data-types.md)**

**TRUE** to enable CPU optimizations; otherwise **FALSE**.

</dd> </dl>

## Return value

Type: **[**D3DX\_CPU\_OPTIMIZATION**](d3dx-cpu-optimization.md)**

Returns the type of CPU detected, and for which optimizations exist (see [**D3DX\_CPU\_OPTIMIZATION**](d3dx-cpu-optimization.md)).

## Requirements



| Requirement | Value |
|--------------------|-----------------------------------------------------------------------------------------|
| Header<br/>  | <dl> <dt>D3DX10Math.h</dt> </dl> |
| Library<br/> | <dl> <dt>D3DX10.lib</dt> </dl>   |



## See also

<dl> <dt>

[Math Functions](d3d10-graphics-reference-d3dx10-functions-math.md)
</dt> </dl>

 

 
