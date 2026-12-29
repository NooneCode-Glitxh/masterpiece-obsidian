---
type: guide
from: "playcanvas/developer-site"
source: "https://github.com/playcanvas/developer-site/blob/HEAD/docs/user-manual/graphics/posteffects/legacy/fxaa.md"
licence: "MIT"
trust: project docs
made: build.py
---

:::warning[Deprecated]

This legacy effect is deprecated. Use the multisampling, the temporal anti-aliasing or the SMAA of [CameraFrame](/user-manual/graphics/posteffects/cameraframe) instead. See [Migrating to CameraFrame](/user-manual/graphics/posteffects/legacy#migrating-to-cameraframe).

:::

Fast Approximate Anti-Aliasing (FXAA) is an anti-aliasing algorithm created by NVIDIA. It provides an easy and fast way to add anti-aliasing to your scene.

Here is an image without the effect:

![Image without effect](/img/user-manual/graphics/posteffects/legacy/without-effects.webp)

And the same image with the effect applied:

![Image with effect](/img/user-manual/graphics/posteffects/legacy/with-fxaa.webp)

Find the post-processing effect script on [GitHub](https://github.com/playcanvas/engine/blob/main/scripts/posteffects/posteffect-fxaa.js).
