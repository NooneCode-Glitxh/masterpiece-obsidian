---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3dhlsl/rwbyteaddressbuffer-load-float-.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# RWByteAddressBuffer::Load(int) function

Gets one value.

## Syntax


``` syntax
uint Load(
  in int Location
);
```



## Parameters

<dl> <dt>

*Location* \[in\]
</dt> <dd>

Type: **int**

The location of the buffer.

</dd> </dl>

## Return value

Type: **uint**

One value.

## Remarks

This function is supported for the following types of shaders:



| Vertex | Hull | Domain | Geometry | Pixel | Compute |
|--------|------|--------|----------|-------|---------|
|        |      |        |          | x     | x       |



 

## See also

<dl> <dt>

[Load methods](rwbyteaddressbuffer-load.md)
</dt> </dl>

 

 




