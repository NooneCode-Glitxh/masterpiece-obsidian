---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/dxmath/ovw-xmmatrix-operators.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# XMMATRIX Operators

The [**XMMATRIX**](/windows/win32/api/directxmath/ns-directxmath-xmmatrix) structure exposes the following operators.

> [!Note]  
> The operators listed here are only available under C++.

 

## In this section



| Methods                                                    | Description                                                                                                                                                                                   |
|------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [**operator \***](/windows/win32/api/directxmath/nf-directxmath-xmmatrix-operator-mult)<br/>    | Performs a matrix multiplication of the current instance of `XMMATRIX` by another instance of `XMMATRIX`.<br/>                                                                          |
| [**operator \*=**](/windows/win32/api/directxmath/nf-directxmath-xmmatrix-operator-mult-assign)<br/> | Performs a matrix multiplication of the current instance of `XMMATRIX` by another instance of `XMMATRIX` and returns a reference to the current instance, which has been updated. <br/> |
| [**operator =**](/windows/win32/api/directxmath/nf-directxmath-xmmatrix-operator-assign)<br/>      | Assigns the matrix data of one instance of `XMMATRIX` to the current instance of `XMMATRIX` and returns a `reference` to the current instance. <br/>                                    |
| [**operator ()**](xmmatrix-operator-parens.md)<br/> | Accesses specific matrix elements referenced by row and column from the current instance of `XMMATRIX`. <br/>                                                                           |



 

## Related topics

<dl> <dt>

[XMMATRIX Extensions](ovw-xmmatrix-extensions.md)
</dt> <dt>

**Reference**
</dt> <dt>

[**XMMATRIX**](/windows/win32/api/directxmath/ns-directxmath-xmmatrix)
</dt> </dl>

 

 
