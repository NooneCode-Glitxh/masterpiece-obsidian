---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3dhlsl/texture2darray-gather.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Texture2DArray::Gather methods

Returns the four texel values of a [**Texture2DArray**](sm5-object-texture2darray.md) that would be used in a bi-linear filtering operation.

See the documentation on [gather4](./gather4--sm5---asm-.md) for more information describing the underlying DXBC instruction.

### Overload list



| Method                                                                | Description                                                                                                               |
|:----------------------------------------------------------------------|:--------------------------------------------------------------------------------------------------------------------------|
| [**Gather(S,float,int)**](sm5-object-texture2darray-gather.md)        | Returns the four texel values that would be used in a bi-linear filtering operation.<br/>                                 |
| [**Gather(S,float,int,uint)**](t2darray-gather-s-float-int-uint-.md)  | Returns the four texel values that would be used in a bi-linear filtering operation, along with tile-mapping status.<br/> |



## See also

<dl> <dt>

[Texture2DArray](sm5-object-texture2darray.md)
</dt> </dl>

 

