---
type: idea
words: 543
sources: 4
source: "https://en.wikipedia.org/w/index.php?oldid=1389081516"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-01
made: build.py
aliases:
  - "Gouraud shading"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2e/Gouraud_triangle.svg/500px-Gouraud_triangle.svg.png"
---

# Gouraud shading

![Gouraud shading|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2e/Gouraud_triangle.svg/500px-Gouraud_triangle.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Gouraud_triangle.svg)*

**Gouraud shading** , named after Henri Gouraud, is an interpolation method used in computer graphics to produce continuous [[Shading|shading]] of surfaces represented by polygon meshes. In practice, Gouraud shading is most often used to achieve continuous lighting on triangle meshes by computing the lighting at the corners of each triangle and linearly interpolating the resulting colours for each pixel covered by the triangle. Gouraud first published the technique in 1971. However, enhanced hardware support for superior shading models has yielded Gouraud shading largely obsolete in modern rendering.

## Description

Gouraud shading works as follows: An estimate to the surface normal of each vertex in a polygonal 3D model is either specified for each vertex or found by averaging the surface normals of the polygons that meet at each vertex. Using these estimates, lighting computations based on a reflection model, e.g. the [[Phong reflection model]], are then performed to produce colour intensities at the vertices. For each screen pixel that is covered by the polygonal mesh, colour intensities can then be interpolated from the colour values calculated at the vertices.

## Comparison with other shading techniques

Gouraud shading is considered superior to flat shading and requires significantly less processing than [[Phong shading]], but usually results in a faceted look.

In comparison to Phong shading, Gouraud shading's strength and weakness lies in its interpolation. If a mesh covers more pixels in screen space than it has vertices, interpolating colour values from samples of expensive lighting calculations at vertices is less processor intensive than performing the lighting calculation for each pixel as in Phong shading. However, highly localized lighting effects (such as [[Specular highlight|specular highlight]]s, e.g. the glint of reflected light on the surface of an apple) will not be rendered correctly, and if a highlight lies in the middle of a polygon, but does not spread to the polygon's vertex, it will not be apparent in a Gouraud rendering; conversely, if a highlight occurs at the vertex of a polygon, it will be rendered correctly at this vertex (as this is where the lighting model is applied), but will be spread unnaturally across all neighboring polygons via the interpolation method.

The problem is easily spotted in a rendering which ought to have a specular highlight moving smoothly across the surface of a model as it rotates. Gouraud shading will instead produce a highlight continuously fading in and out across neighboring portions of the model, peaking in intensity when the intended specular highlight aligns with a vertex of the model. While this problem can be fixed by increasing the density of vertices in the object, at some point the diminishing returns of this approach will favour switching to a more detailed shading model.

## Linear vs. hyperbolic interpolation

Gouraud's original paper described linear color interpolation. In 1992, James F. Blinn published an efficient algorithm for hyperbolic interpolation that is used in GPUs as a perspective correct alternative to linear interpolation. Both the linear and hyperbolic variants of interpolation of colors from vertices to pixels are commonly called "Gouraud shading".

## Mach bands

Any linear interpolation of intensity causes derivative discontinuities which triggers Mach bands, a common visual artifact of Gouraud shading.

## See also

- [[List of common shading algorithms]]
- [[Blinn–Phong reflection model]]
- [[Phong shading]]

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

- Computer Display of Curved Surfaces, Doctoral Thesis, University of Utah: <http://content.lib.utah.edu/cdm/ref/collection/uspace/id/4477>
- Continuous shading of curved surfaces: <http://page.mi.fu-berlin.de/block/htw-lehre/wise2012_2013/bel_und_rend/skripte/gouraud1971.pdf>
- Seminal Graphics: Pioneering efforts that shaped the field, ACM Press: <https://archive.org/details/seminalgraphicsp00wolf>
- Hyperbolic Interpolation: <https://resolver.caltech.edu/CaltechAUTHORS:20191107-073429669>

---
Text from Wikipedia, "Gouraud shading", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1389081516), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
