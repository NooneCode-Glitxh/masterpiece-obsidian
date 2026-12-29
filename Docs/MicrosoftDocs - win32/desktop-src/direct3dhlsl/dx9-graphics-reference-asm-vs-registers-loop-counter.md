---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3dhlsl/dx9-graphics-reference-asm-vs-registers-loop-counter.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Loop Counter Register (HLSL VS reference)

The only register in this bank is the current loop counter (aL) register. It automatically gets incremented in each execution of the [loop - vs](loop---vs.md)...[endloop - vs](endloop---vs.md) block. So it can be used in the block for relative addressing if needed and is invalid to use it outside the loop.

## Related topics

<dl> <dt>

[Vertex Shader Registers](dx9-graphics-reference-asm-vs-registers.md)
</dt> </dl>

 

 




