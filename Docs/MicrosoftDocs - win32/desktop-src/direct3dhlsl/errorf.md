---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3dhlsl/errorf.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# errorf function

Submits an error message to the information queue.

## Syntax

``` syntax
void errorf(
   string format,
    argument ...
);
```

## Parameters

<dl> <dt>

*format* 
</dt> <dd>

The format string.

</dd> <dt>

*argument ...* 
</dt> <dd>

Optional arguments.

</dd> </dl>

## Return value

This function does not return a value.

## Remarks

This operation does nothing on devices that do not support it.

### Minimum Shader Model

This function is supported in the following shader models.



| Shader Model                                                        | Supported |
|---------------------------------------------------------------------|-----------|
| [Shader Model 4 (DirectX HLSL) or later.](dx-graphics-hlsl-sm3.md) | yes       |



 

## See also

<dl> <dt>

[Intrinsic Functions](dx-graphics-hlsl-intrinsic-functions.md)
</dt> </dl>

 

 




