---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3d11/id3dx11effectvariable-asclassinstance.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# ID3DX11EffectVariable::AsClassInstance method

Get a class-instance variable.

## Syntax


```C++
ID3DX11EffectClassInstanceVariable* AsClassInstance();
```



## Parameters

This method has no parameters.

## Return value

Type: **[**ID3DX11EffectClassInstanceVariable**](id3dx11effectclassinstancevariable.md)\***

A pointer to class-instance variable. See [**ID3DX11EffectClassInstanceVariable**](id3dx11effectclassinstancevariable.md).

## Remarks

> [!Note]  
> The DirectX SDK does not supply any compiled binaries for effects. You must use Effects 11 source to build your effects-type application. For more information about using Effects 11 source, see [Differences Between Effects 10 and Effects 11](d3d11-graphics-programming-guide-effects-differences.md).

 

## Requirements



| Requirement | Value |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Header<br/>  | <dl> <dt>D3dx11effect.h</dt> </dl>                                                    |
| Library<br/> | <dl> <dt>N/A (An Effects 11 library is available online as shared source.)</dt> </dl> |



## See also

<dl> <dt>

[ID3DX11EffectVariable](id3dx11effectvariable.md)
</dt> </dl>

 

 





