---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/dxmath/xmvector-operator-mul.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# operator \* operators

Multiplication operators

### Overload list




| Operator | Description | 
|----------|-------------|
| [**XMVECTOR::operator * (float,XMVECTOR)**](/previous-versions/windows/desktop/legacy/ee421390(v=vs.85)) | Multiply a floating point value by an instance of <code>XMVECTOR</code>, returning the result a new instance of <code>XMVECTOR</code>.<br> The <code>operator *</code> multiplies a floating point value against each component of an instance of [**XMVECTOR Data Type**](xmvector-data-type.md), returning a new <code>XMVECTOR</code> instance whose components contain the result. <br> **Note:** This operator is only available under C++.<br> | 
| [**XMVECTOR::operator * (XMVECTOR,float)**](/previous-versions/windows/desktop/legacy/ee421391(v=vs.85)) | Multiply an instance of <code>XMVECTOR</code> by a floating point value, returning the result a new instance of <code>XMVECTOR</code>.<br> The <code>operator *</code> multiplies each component of an instance of [**XMVECTOR Data Type**](xmvector-data-type.md) by a floating point value, returning a new <code>XMVECTOR</code> instance whose components contain the result. <br> **Note:** This operator is only available under C++.<br> | 
| [**XMVECTOR::operator * (XMVECTOR,XMVECTOR)**](/previous-versions/windows/desktop/legacy/ee421392(v=vs.85)) | Multiplies one instance of <code>XMVECTOR</code> by a second instance, returning the result in a third instance. <br> The <code>operator *</code> multiplies each component of an instance of [**XMVECTOR Data Type**](xmvector-data-type.md) by the corresponding component in a second instance of <code>XMVECTOR</code>, returning a new <code>XMVECTOR</code> instance containing the result. <br> **Note:** This operator is only available under C++.<br> | 




## See also

<dl> <dt>

[XMVECTOR Operators](ovw-xmvector-operators.md)
</dt> <dt>

**Reference**
</dt> <dt>

[**XMVECTOR Data Type**](xmvector-data-type.md)
</dt> </dl>

 

 
