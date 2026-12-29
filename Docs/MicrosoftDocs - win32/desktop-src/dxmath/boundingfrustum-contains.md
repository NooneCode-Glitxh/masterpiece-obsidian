---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/dxmath/boundingfrustum-contains.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# BoundingFrustum.Contains methods

Tests whether the [**BoundingFrustum**](/windows/desktop/api/directxcollision/ns-directxcollision-boundingfrustum) contains a specified object.

### Overload list

| Method | Description |
|-|-|
| [**BoundingFrustum::Contains (const BoundingBox&)**](/windows/desktop/api/directxcollision/nf-directxcollision-boundingfrustum-contains(constboundingbox_)) | Tests whether the [**BoundingFrustum**](/windows/desktop/api/directxcollision/ns-directxcollision-boundingfrustum) contains the specified [**BoundingBox**](/windows/desktop/api/DirectXCollision/ns-directxcollision-boundingbox). |
| [**BoundingFrustum::Contains (const BoundingFrustum&)**](/windows/desktop/api/directxcollision/nf-directxcollision-boundingfrustum-contains(constboundingfrustum_)) | Tests whether the [**BoundingFrustum**](/windows/desktop/api/directxcollision/ns-directxcollision-boundingfrustum) contains the specified **BoundingFrustum**. |
| [**BoundingFrustum::Contains (const BoundingOrientedBox&)**](/windows/desktop/api/directxcollision/nf-directxcollision-boundingfrustum-contains(constboundingorientedbox_)) | Tests whether the [**BoundingFrustum**](/windows/desktop/api/directxcollision/ns-directxcollision-boundingfrustum) contains the specified [**BoundingOrientedBox**](/windows/desktop/api/directxcollision/ns-directxcollision-boundingorientedbox). |
| [**BoundingFrustum::Contains (const BoundingSphere&)**](/windows/desktop/api/directxcollision/nf-directxcollision-boundingfrustum-contains(constboundingsphere_)) | Tests whether the [**BoundingFrustum**](/windows/desktop/api/directxcollision/ns-directxcollision-boundingfrustum) contains the specified [**BoundingSphere**](/windows/desktop/api/directxcollision/ns-directxcollision-boundingsphere). |
| [**BoundingFrustum::Contains (FXMVECTOR)**](/windows/desktop/api/directxcollision/nf-directxcollision-boundingfrustum-contains) | Tests whether the [**BoundingFrustum**](/windows/desktop/api/directxcollision/ns-directxcollision-boundingfrustum) contains the specified point. |
| [**BoundingFrustum::Contains (FXMVECTOR, FXMVECTOR, FXMVECTOR)**](/windows/desktop/api/directxcollision/nf-directxcollision-boundingfrustum-contains(fxmvector_fxmvector_fxmvector)) | Tests whether the [**BoundingFrustum**](/windows/desktop/api/directxcollision/ns-directxcollision-boundingfrustum) contains the specified triangle. |

## See also

* [BoundingFrustum methods](/windows/desktop/dxmath/boundingfrustum-methods)
* [BoundingFrustum](/windows/desktop/api/directxcollision/ns-directxcollision-boundingfrustum)
* [DirectXMath Programming Reference](/windows/desktop/dxmath/ovw-xnamath-reference)
