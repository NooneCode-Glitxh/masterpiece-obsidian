---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/dxmath/boundingsphere-intersects.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# BoundingSphere.Intersects methods

Tests the BoundingSphere for intersection with an object.

### Overload list



| Method                                                                                         | Description                                                                                                                              |
|:-----------------------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------|
| [**BoundingSphere::Intersects (XMVECTOR)**](/windows/win32/api/directxcollision/nf-directxcollision-boundingsphere-intersects(fxmvector))                   | Tests the BoundingSphere for intersection with a Plane.<br/>                                                                       |
| [**BoundingSphere::Intersects (const BoundingBox&)**](/windows/win32/api/directxcollision/nf-directxcollision-boundingsphere-intersects(constboundingbox_))         | Tests the BoundingSphere for intersection with a BoundingBox.<br/>                                                                 |
| [**BoundingSphere::Intersects (const BoundingSphere&)**](/previous-versions/windows/desktop/legacy/hh437826(v=vs.85))      | Tests the BoundingSphere for intersection with a BoundingSphere.<br/>                                                              |
| [**BoundingSphere::Intersects (const BoundingFrustum&)**](/windows/win32/api/directxcollision/nf-directxcollision-boundingsphere-intersects(constboundingfrustum_))     | Test the [**BoundingSphere**](/windows/win32/api/directxcollision/ns-directxcollision-boundingsphere) for intersection with a [**BoundingFrustum**](/windows/win32/api/directxcollision/ns-directxcollision-boundingfrustum).<br/>         |
| [**BoundingSphere::Intersects (XMVECTOR,XMVECTOR,float&)**](/windows/win32/api/directxcollision/nf-directxcollision-boundingsphere-intersects(fxmvector_fxmvector_float_))   | Tests the BoundingSphere for intersection with a ray.<br/>                                                                         |
| [**BoundingSphere::Intersects (XMVECTOR,XMVECTOR,XMVECTOR)**](/windows/win32/api/directxcollision/nf-directxcollision-boundingsphere-intersects(fxmvector_fxmvector_fxmvector)) | Tests the BoundingSphere for intersection with a triangle.<br/>                                                                    |
| [**BoundingSphere::Intersects (const BoundingOrientedBox&)**](/windows/win32/api/directxcollision/nf-directxcollision-boundingsphere-intersects(constboundingorientedbox_)) | Test the [**BoundingSphere**](/windows/win32/api/directxcollision/ns-directxcollision-boundingsphere) for intersection with a [**BoundingOrientedBox**](/windows/win32/api/directxcollision/ns-directxcollision-boundingorientedbox).<br/> |



## See also

<dl> <dt>

[Methods](boundingsphere-methods.md)
</dt> <dt>

**Reference**
</dt> <dt>

[**BoundingSphere**](/windows/win32/api/directxcollision/ns-directxcollision-boundingsphere)
</dt> </dl>

 

 
