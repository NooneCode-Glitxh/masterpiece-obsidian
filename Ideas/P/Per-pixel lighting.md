---
type: idea
words: 814
sources: 4
source: "https://en.wikipedia.org/w/index.php?oldid=1358505953"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-06-09
made: build.py
aliases:
  - "Per-pixel lighting"
---

# Per-pixel lighting

In computer graphics, **per-pixel lighting** refers to any technique for [[Computer graphics lighting|lighting]] an image or scene that calculates illumination for each pixel on a rendered image. This is in contrast to other popular methods of lighting such as [[Gouraud shading|vertex lighting]], which calculates illumination at each vertex of a 3D model and then interpolates the resulting values over the model's faces to calculate the final per-pixel color values.

Per-pixel lighting is commonly used with techniques, such as blending, alpha blending, alpha to coverage, anti-aliasing, texture filtering, clipping, [[Hidden-surface determination|hidden-surface determination]], [[Z-buffering]], [[Stencil buffer|stencil buffer]]ing, [[Shading|shading]], mipmapping, normal mapping, bump mapping, displacement mapping, parallax mapping, [[Shadow mapping|shadow mapping]], specular mapping, [[Shadow volume|shadow volume]]s, [[High-dynamic-range rendering|high-dynamic-range rendering]], [[Ambient occlusion|ambient occlusion]] ([[Screen space ambient occlusion|screen space ambient occlusion]], [[Screen space directional occlusion|screen space directional occlusion]], [[Ray-traced ambient occlusion|ray-traced ambient occlusion]]), [[Ray tracing (graphics)|ray tracing]], [[Global illumination|global illumination]], and tessellation. Each of these techniques provides some additional data about the surface being lit or the scene and light sources that contributes to the final look and feel of the surface.

Most modern video game engines implement lighting using per-pixel techniques instead of vertex lighting to achieve increased detail and realism. The [[Id Tech 4|id Tech 4]] engine, used to develop such games as *[[Brink (video game)|Brink]]* and *[[Doom 3]]*, was one of the first game engines to implement a completely per-pixel shading engine. All versions of the CryENGINE, Frostbite Engine, and [[Unreal Engine]], among others, also implement per-pixel shading techniques.

[[Deferred shading]] is a recent development in per-pixel lighting notable for its use in the Frostbite Engine and *[[Battlefield 3]]*. Deferred shading techniques are capable of rendering potentially large numbers of small lights inexpensively (other per-pixel lighting approaches require full-screen calculations for each light in a scene, regardless of size).

## History

While only recently have personal computers and video hardware become powerful enough to perform full per-pixel shading in real-time applications such as games, many of the core concepts used in per-pixel lighting models have existed for decades.

Frank Crow published a paper describing the theory of [[Shadow volume|shadow volume]]s in 1977. This technique uses the [[Stencil buffer|stencil buffer]] to specify areas of the screen that correspond to surfaces that lie in a "shadow volume", or a shape representing a volume of space eclipsed from a light source by some object. These shadowed areas are typically shaded after the scene is rendered to buffers by storing shadowed areas with the stencil buffer.

Jim Blinn first introduced the idea of normal mapping in a 1978 SIGGRAPH paper. Blinn pointed out that the earlier idea of unlit texture mapping proposed by Edwin Catmull was unrealistic for simulating rough surfaces. Instead of mapping a texture onto an object to simulate roughness, Blinn proposed a method of calculating the degree of lighting a point on a surface should receive based on an established "perturbation" of the normals across the surface.

## Hardware rendering

Real-time applications, such as video games, usually implement per-pixel lighting through the use of pixel shaders, allowing the GPU hardware to process the effect. The scene to be rendered is first rasterized onto a number of buffers storing different types of data to be used in rendering the scene, such as depth, normal direction, and diffuse color. Then, the data is passed into a shader and used to compute the final appearance of the scene, pixel-by-pixel.

[[Deferred shading]] is a per-pixel shading technique that has recently become feasible for games. With deferred shading, a "g-buffer" is used to store all terms needed to shade a final scene on the pixel level. The format of this data varies from application to application depending on the desired effect, and can include normal data, positional data, specular data, diffuse data, emissive maps and albedo, among others. Using multiple render targets, all of this data can be rendered to the g-buffer with a single pass, and a shader can calculate the final color of each pixel based on the data from the g-buffer in a final "deferred pass". Because deferred shading assumes only one visible fragment per pixel sample, transparent objects are generally handled in a separate forward pass.

Forward+ (also known as tiled forward shading) is an evolution that adds a light culling stage using compute shaders to the forward rendering pipeline. By culling lights into screen-space tiles, it can support thousands of lights while maintaining support for transparency and multisample anti-aliasing (MSAA). Clustered shading is a further refinement that subdivides the view frustum into 3D clusters to handle depth discontinuities more efficiently.

## Software rendering

Per-pixel lighting is also performed in software on many high-end commercial rendering applications which typically do not render at interactive framerates. This is called offline rendering or [[Software rendering|software rendering]]. NVidia's mental ray rendering software, which is integrated with such suites as Autodesk's Softimage is a well-known example.

## See also

- [[Phong shading]]
- Stencil shadow volumes
- Unified lighting and shadowing
- Bit blit
- Bitmap
- [[Texture atlas]]
- Color depth
- Bounding volume
- Pixel-art scaling algorithms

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

- Forward Rendering vs. Deferred Rendering: <https://gamedevelopment.tutsplus.com/articles/forward-rendering-vs-deferred-rendering--gamedev-12342>
- Deferred Shading for Order-Independent Transparency, Eurographics Association: <https://diglib.eg.org/server/api/core/bitstreams/0290a065-023d-4975-9a16-abd47e7ae40c/content>
- Forward+: Bringing Deferred Lighting to the Next Level, Eurographics: <https://takahiroharada.wordpress.com/wp-content/uploads/2015/04/forward_plus.pdf>
- Clustered Deferred and Forward Shading, High Performance Graphics: <https://www.cse.chalmers.se/~olaolss/get_file.php?filename=publications/clustered_shading_hpg2012.pdf>

---
Text from Wikipedia, "Per-pixel lighting", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1358505953), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
