---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3dhlsl/sv-domainlocation.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# SV\_DomainLocation

Defines the location on the hull of the current domain point being evaluated.

## Type



| Type       | Input topology               |
|--------|----------------|
| float2 | quad patch     |
| float3 | tri patch      |
| float2 | isoline        |



 

## Remarks

This system value is required.

This function is supported in the following types of shaders:



| Vertex | Hull | Domain | Geometry | Pixel | Compute |
|--------|------|--------|----------|-------|---------|
|        |      | x      |          |       |         |



 

## See also

<dl> <dt>

[Semantics](dx-graphics-hlsl-semantics.md)
</dt> <dt>

[Shader Model 5](d3d11-graphics-reference-sm5.md)
</dt> </dl>

 

 




