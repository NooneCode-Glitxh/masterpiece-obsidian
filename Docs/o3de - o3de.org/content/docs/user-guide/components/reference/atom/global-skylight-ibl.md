---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/components/reference/atom/global-skylight-ibl.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

The **Global Skylight (IBL)** component provides Specular and Diffuse image-based lighting using cubemaps.  This is also known as **Global IBL**.


## Provider ##

[Atom Gem](/docs/user-guide/gems/reference/rendering/atom/atom/)


## Properties

![global-skylight-ibl-component-base-properties](/images/user-guide/components/reference/atom/global-skylight-ibl/global-skylight-ibl-base-properties-ui.png)

| Property | Description | Values | Default |
|-|-|-|-|
| **Diffuse Image** | Specifies the cubemap image to use for Diffuse IBL in the scene. |  |  |
| **Specular Image** | Specifies the cubemap image to use for Specular IBL in the scene. |  |  |
| **Exposure** | Specifies the exposure to use when applying the IBL cubemaps to the scene. | `-5.0` to `5.0` | `0.0` |