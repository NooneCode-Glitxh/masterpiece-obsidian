---
type: idea
words: 330
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1355358194"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-05-21
made: build.py
aliases:
  - "Multiple Render Targets"
---

# Multiple Render Targets

In the field of 3D computer graphics, **Multiple Render Targets**, or MRT, is a feature of modern graphics processing units (GPUs) that allows the programmable rendering pipeline to render images to multiple render target textures at once. These textures can then be used as inputs to other shaders or as texture maps applied to 3D models. Introduced by OpenGL 2.0 and Direct3D 9, MRT can be invaluable to real-time 3D applications such as video games. Before the advent of MRT, a programmer would have to issue a command to the GPU to draw the 3D scene once for each render target texture, resulting in redundant vertex transformations which, in a real-time program expected to run as fast as possible, can be quite time-consuming. With MRT, a programmer creates a pixel shader that returns an output value for each render target. This pixel shader then renders to all render targets with a single draw command.

A common use of MRT is [[Deferred shading|deferred shading]], a shading process which, unlike forward shading, performs lighting calculations on an entire 3D scene at once instead of on each individual object. To do this in real-time, MRT is used to store the required information for the lighting calculations in multiple render targets. In deferred shading, this set of textures is commonly called a geometry buffer, or G-buffer. These are then used after the entire scene has been drawn to calculate the lit final image. Typically one render target holds color and surface information of objects, while another contains the surface normals and depth information of the scene which are used to calculate the reflection of light. Additional render targets can be used to store information such as the specularity of the surface and [[Ambient occlusion|ambient occlusion]] data. However, deferred-shading pipelines that rely on MRT can require large G-buffers and significant memory bandwidth, particularly when combined with multisample anti-aliasing (MSAA).

## See also

- Deferred Shading, a [[Shading|shading]] process that relies heavily on MRT to perform in real-time

## Games linked to this

```base
filters:
  and:
    - note.type == "game"
    - file.hasLink(this.file)
views:
  - type: table
    name: Games
    limit: 200
    order:
      - file.name
      - note.year
      - note.genre
      - note.developer
      - note.words
    sort:
      - property: note.words
        direction: DESC
```

## Where the facts come from

- Multiple Render Targets, developer.playcanvas.com: <https://developer.playcanvas.com/user-manual/graphics/advanced-rendering/multiple-render-targets/>
- Evolving the Real-Time Graphics Pipeline for Micropolygon Rendering, graphics.stanford.edu: <https://graphics.stanford.edu/~kayvonf/papers/kayvonf_dissertation.pdf>
- Chapter 9. Deferred Shading in S.T.A.L.K.E.R., NVIDIA Developer: <https://developer.nvidia.com/gpugems/gpugems2/part-ii-shading-lighting-and-shadows/chapter-9-deferred-shading-stalker>
- Deferred Attribute Interpolation for Memory-Efficient Deferred Shading, diglib.eg.org: <https://diglib.eg.org/server/api/core/bitstreams/76f1d4fc-43e6-4669-9a34-ee794426cea8/content>
- Multisample anti-aliasing in deferred rendering, diglib.eg.org: <https://diglib.eg.org/server/api/core/bitstreams/6839f5a2-c94c-4c18-9945-680663ccb097/content>

---
Text from Wikipedia, "Multiple Render Targets", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1355358194), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
