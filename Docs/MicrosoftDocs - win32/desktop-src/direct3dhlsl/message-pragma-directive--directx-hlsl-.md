---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3dhlsl/message-pragma-directive--directx-hlsl-.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# message pragma Directive

Pragma directive that produces compiler-time messages.



| \#pragma message("*token-string*") |
|-----------------------------------|



 

## Parameters



| Item                                                                                    | Description                  |
|-----------------------------------------------------------------------------------------|------------------------------|
| <span id="token-string"></span><span id="TOKEN-STRING"></span>*token-string*<br/> | Compiler message.<br/> |



 

## Examples

The following example demonstrates message processing during preprocessing.


```
#pragma message "Debugging flag set."
```



## See also

<dl> <dt>

[Preprocessor Directives (DirectX HLSL)](dx-graphics-hlsl-appendix-preprocessor.md)
</dt> <dt>

[\#pragma Directive (DirectX HLSL)](dx-graphics-hlsl-appendix-pre-pragma.md)
</dt> </dl>

 

 





