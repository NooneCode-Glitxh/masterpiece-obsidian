---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3dhlsl/break-p---ps.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# breakp - ps

Conditionally break out of the current loop at the nearest [endloop - ps](endloop---ps.md) or [endrep - ps](endrep---ps.md). Use one of the components of the predicate register as a condition to determine whether or not to perform the instruction.

## Syntax



| breakp \[!\]p0.{x\|y\|z\|w} |
|-----------------------------|



 

Where:

-   \[!\] is an optional negate modifier.
-   p0 is the [Predicate Register](dx9-graphics-reference-asm-ps-registers-predicate.md).
-   {x\|y\|z\|w} is the required replicate swizzle on p0.

## Remarks



| Pixel shader versions | 1\_1 | 1\_2 | 1\_3 | 1\_4 | 2\_0 | 2\_x | 2\_sw | 3\_0 | 3\_sw |
|-----------------------|------|------|------|------|------|------|-------|------|-------|
| breakp                |      |      |      |      |      | x    | x     | x    | x     |



 

## Related topics

<dl> <dt>

[Pixel Shader Instructions](dx9-graphics-reference-asm-ps-instructions.md)
</dt> </dl>

 

 




