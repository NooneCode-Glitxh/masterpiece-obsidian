---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3d10/d3d10-effect-variable.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# D3D10\_EFFECT\_VARIABLE Constants

These constants apply to effect variables.



| \#define                                       | Description  | Value                                                                                                                                                                                                                                                             |
|------------------------------------------------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D3D10\_EFFECT\_VARIABLE\_ANNOTATION            | 1 << 0 | Indicates that this is an annotation or a global variable.                                                                                                                                                                                                        |
| D3D10\_EFFECT\_VARIABLE\_POOLED                | 1 << 1 | Indicates that this variable or constant buffer resides in an effect pool. If this flag is not set, then the variable resides in a standalone effect or a child effect (standalone effects return false from [**ID3D10Effect::IsPool**](/windows/desktop/api/D3D10Effect/nf-d3d10effect-id3d10effect-ispool). |
| D3D10\_EFFECT\_VARIABLE\_EXPLICIT\_BIND\_POINT | 1 << 2 | Indicates that the variable has been explicitly bound using the register keyword.                                                                                                                                                                                 |



 

These flags are defined as macros in d3d10effect.h.

## Related topics

<dl> <dt>

[Effect Constants (Direct3D 10)](d3d10-graphics-reference-effect-constants.md)
</dt> </dl>

 

 



