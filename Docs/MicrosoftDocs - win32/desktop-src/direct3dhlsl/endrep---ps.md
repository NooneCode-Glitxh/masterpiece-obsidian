---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3dhlsl/endrep---ps.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# endrep - ps

End a [rep - ps](rep---ps.md)...endrep block.

## Syntax



| endrep |
|--------|



 

## Remarks



| Pixel shader versions | 1\_1 | 1\_2 | 1\_3 | 1\_4 | 2\_0 | 2\_x | 2\_sw | 3\_0 | 3\_sw |
|-----------------------|------|------|------|------|------|------|-------|------|-------|
| endrep                |      |      |      |      |      | x    | x     | x    | x     |



 

## Example


```
rep i2
    add r0, r0, c0
endrep  
```



## Related topics

<dl> <dt>

[Pixel Shader Instructions](dx9-graphics-reference-asm-ps-instructions.md)
</dt> </dl>

 

 




