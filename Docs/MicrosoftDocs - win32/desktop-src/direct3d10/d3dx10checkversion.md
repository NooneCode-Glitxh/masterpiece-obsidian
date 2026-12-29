---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3d10/d3dx10checkversion.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# D3DX10CheckVersion function

Verify that the version of D3DX you compiled with is the version that you are running.

## Syntax


```C++
HRESULT D3DX10CheckVersion(
  _In_ UINT D3DSdkVersion,
  _In_ UINT D3DX10SdkVersion
);
```



## Parameters

<dl> <dt>

*D3DSdkVersion* \[in\]
</dt> <dd>

Type: **[**UINT**](../winprog/windows-data-types.md)**

Use D3D10\_SDK\_VERSION. See remarks.

</dd> <dt>

*D3DX10SdkVersion* \[in\]
</dt> <dd>

Type: **[**UINT**](../winprog/windows-data-types.md)**

Use D3DX10\_SDK\_VERSION. See remarks.

</dd> </dl>

## Return value

Type: **[**HRESULT**](https://msdn.microsoft.com/library/Bb401631(v=MSDN.10).aspx)**

If the version doesn't match, the function will return FALSE (a number less than or equal to 0, the number itself has no meaning).

## Remarks

Use this function during the initialization of your application.


```
HRESULT hr;
    
if( FAILED( D3DX10CheckVersion(D3D10_SDK_VERSION, D3DX10_SDK_VERSION) ) )
    return E_FAIL;
```



## Requirements



| Requirement | Value |
|--------------------|-----------------------------------------------------------------------------------------|
| Header<br/>  | <dl> <dt>D3DX10Core.h</dt> </dl> |
| Library<br/> | <dl> <dt>D3DX10.lib</dt> </dl>   |



## See also

<dl> <dt>

[General Purpose Functions](d3d10-graphics-reference-d3dx10-functions-general-purpose.md)
</dt> </dl>

 

 
