---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3dhlsl/texturecube-gathercmp.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# TextureCube::GatherCmp methods

For four texel values of a [**TextureCube**](texturecube.md) that would be used in a bi-linear filtering operation, returns their comparison against a compare value.

See the documentation on [gather4_c](./gather4-c--sm5---asm-.md) for more information describing the underlying DXBC instruction.

### Overload list



| Method                                                                       | Description                                                                                                      |
|:-----------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------|
| [**GatherCmp(S,float,float,uint)**](tcube-gathercmp-s-float-float-uint-.md) | Samples and compares a texture and returns all four components along with status about the operation.<br/> |



## See also

<dl> <dt>

[**TextureCube**](texturecube.md)
</dt> </dl>

 

