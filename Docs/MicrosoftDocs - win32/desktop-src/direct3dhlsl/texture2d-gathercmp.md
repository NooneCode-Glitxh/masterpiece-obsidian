---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3dhlsl/texture2d-gathercmp.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Texture2D::GatherCmp methods

For four texel values of a [**Texture2D**](sm5-object-texture2d.md) that would be used in a bi-linear filtering operation, returns their comparison against a compare value.

See the documentation on [gather4_c](./gather4-c--sm5---asm-.md) for more information describing the underlying DXBC instruction.

### Overload list



| Method                                                                             | Description                                                                                                      |
|:-----------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------|
| [**GatherCmp(S,float,float,int)**](sm5-object-texture2d-gathercmp.md)             | Samples and compares a texture and returns all four components.<br/>                                       |
| [**GatherCmp(S,float,float,int,uint)**](t2d-gathercmp-s-float-float-int-uint-.md) | Samples and compares a texture and returns all four components along with status about the operation.<br/> |



## See also

<dl> <dt>

[Texture2D](sm5-object-texture2d.md)
</dt> </dl>

 

