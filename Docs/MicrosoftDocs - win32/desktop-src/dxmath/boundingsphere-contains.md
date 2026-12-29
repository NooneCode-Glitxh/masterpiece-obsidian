---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/dxmath/boundingsphere-contains.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# BoundingSphere.Contains methods

Tests whether the BoundingSphere contains a specified object.

### Overload list



| Method                                                                                     | Description                                                                                                                                      |
|:-------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------|
| [**BoundingSphere::Contains (XMVECTOR)**](/previous-versions/windows/desktop/legacy/hh449621(v=vs.85))                   | Tests whether the BoundingSphere contains a specified point.<br/>                                                                          |
| [**BoundingSphere::Contains (const BoundingBox&)**](/windows/win32/api/directxcollision/nf-directxcollision-boundingsphere-contains(constboundingbox_))         | Tests whether the BoundingSphere contains a specified BoundingBox.<br/>                                                                    |
| [**BoundingSphere::Contains (const BoundingSphere&)**](/windows/win32/api/directxcollision/nf-directxcollision-boundingsphere-contains(constboundingsphere_))      | Tests whether the BoundingSphere contains a specified BoundingSphere.<br/>                                                                 |
| [**BoundingSphere::Contains (const BoundingFrustum&)**](/windows/win32/api/directxcollision/nf-directxcollision-boundingsphere-contains(constboundingfrustum_))     | Tests whether the [**BoundingSphere**](/windows/win32/api/directxcollision/ns-directxcollision-boundingsphere) contains the specified [**BoundingFrustum**](/windows/win32/api/directxcollision/ns-directxcollision-boundingfrustum).<br/>         |
| [**BoundingSphere::Contains (XMVECTOR,XMVECTOR,XMVECTOR)**](/windows/win32/api/directxcollision/nf-directxcollision-boundingsphere-contains(fxmvector_fxmvector_fxmvector)) | Tests whether the BoundingSphere contains a specified triangle.<br/>                                                                       |
| [**BoundingSphere::Contains (const BoundingOrientedBox&)**](/windows/win32/api/directxcollision/nf-directxcollision-boundingsphere-contains(constboundingorientedbox_)) | Tests whether the [**BoundingSphere**](/windows/win32/api/directxcollision/ns-directxcollision-boundingsphere) contains the specified [**BoundingOrientedBox**](/windows/win32/api/directxcollision/ns-directxcollision-boundingorientedbox).<br/> |



## See also

<dl> <dt>

[Methods](boundingsphere-methods.md)
</dt> <dt>

**Reference**
</dt> <dt>

[**BoundingSphere**](/windows/win32/api/directxcollision/ns-directxcollision-boundingsphere)
</dt> </dl>

 

 
