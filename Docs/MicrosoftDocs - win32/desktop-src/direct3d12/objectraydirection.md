---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3d12/objectraydirection.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# ObjectRayDirection

The object-space direction for the current ray. Object-space refers to the space of the current bottom-level acceleration structure.

## Syntax

```
float3 ObjectRayDirection();

```



## Remarks

This function can be called from the following raytracing shader types:

* [**Any Hit Shader**](any-hit-shader.md)
* [**Closest Hit Shader**](closest-hit-shader.md)
* [**Intersection Shader**](intersection-shader.md)





## See also

<dl> <dt>

[Direct3D 12 Raytracing HLSL Reference](direct3d-12-raytracing-hlsl-reference.md)
</dt> </dl>

 

 




