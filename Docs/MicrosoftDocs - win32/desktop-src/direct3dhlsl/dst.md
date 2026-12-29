---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3dhlsl/dst.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# dst function

Calculates a distance vector.

## Syntax

``` syntax
fVector dst(
  in fVector src0,
  in fVector src1
);
```

## Parameters

<dl> <dt>

*src0* \[in\]
</dt> <dd>

Type: **[fVector](dx-graphics-hlsl-vector.md)**

The first vector.

</dd> <dt>

*src1* \[in\]
</dt> <dd>

Type: **[fVector](dx-graphics-hlsl-vector.md)**

The second vector.

</dd> </dl>

## Return value

Type: **[fVector](dx-graphics-hlsl-vector.md)**

The computed distance vector.

## Remarks

This intrinsic function provides the same functionality as the Vertex Shader instruction [dst](dst---vs.md).

## See also

<dl> <dt>

[Intrinsic Functions](dx-graphics-hlsl-intrinsic-functions.md)
</dt> </dl>

 

 




