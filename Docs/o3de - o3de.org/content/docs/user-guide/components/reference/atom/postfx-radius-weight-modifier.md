---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/components/reference/atom/postfx-radius-weight-modifier.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

The **PostFx Radius Weight Modifier** component weights post-processing effects (PostFX) along the radius of a sphere. The sphere is defined by the **Radius** property from the origin of the entity. The PostFX weight is `0.0` at the perimeter of the sphere and linearly interpolates (lerps) as the camera approaches the center, where the PostFX weight is `1.0`.


## Provider

[Atom Gem](/docs/user-guide/gems/reference/rendering/atom/atom/)


## Dependencies

[PostFX Layer component](/docs/user-guide/components/reference/atom/postfx-layer/)


## Base properties

![PostFX Radius Weight Modifier base properties](/images/user-guide/components/reference/atom/post-processing-modifiers/postfx-radius-weight-modifier.png)

| Property | Description | Values | Default |
|-|-|-|-|
| **Radius** | Controls the radius of PostFX's volume's spherical bounds. | `0.0` to infinity |`0.0` |
