---
type: guide
from: "playcanvas/developer-site"
source: "https://github.com/playcanvas/developer-site/blob/HEAD/docs/user-manual/graphics/posteffects/legacy/brightness_contrast.md"
licence: "MIT"
trust: project docs
made: build.py
---

:::warning[Deprecated]

This legacy effect is deprecated. Use the color grading `brightness` and `contrast` of [CameraFrame](/user-manual/graphics/posteffects/cameraframe) instead. See [Migrating to CameraFrame](/user-manual/graphics/posteffects/legacy#migrating-to-cameraframe).

:::

The brightness-contrast effect allows you to modify the brightness and contrast of the rendered image.

Here is an image without the effect:

![Image without effect](/img/user-manual/graphics/posteffects/legacy/without-effects.webp)

And the same image with the effect applied and changes to brightness and contrast:

![Image with effect](/img/user-manual/graphics/posteffects/legacy/with-brightness-contrast.webp)

The built-in brightness-contrast effect has the following attributes:

* **Brightness**: The brightness of the image. Ranges from -1 to 1 (-1 is solid black, 0 no change, 1 solid white).
* **Contrast**: The contrast of the image. Ranges from -1 to 1 (-1 is solid gray, 0 no change, 1 maximum contrast).

Find the post-processing effect script on [GitHub](https://github.com/playcanvas/engine/blob/main/scripts/posteffects/posteffect-brightnesscontrast.js).
