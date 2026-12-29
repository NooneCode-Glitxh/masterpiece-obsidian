---
type: idea
words: 878
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1373668580"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-09-07
made: build.py
aliases:
  - "Back-face culling"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0c/Back_face_culling_skull_example.png/500px-Back_face_culling_skull_example.png"
---

# Back-face culling

![Back-face culling|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0c/Back_face_culling_skull_example.png/500px-Back_face_culling_skull_example.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Back_face_culling_skull_example.png)*

In computer graphics, **back-face culling** determines whether a polygon that is part of a solid needs to be drawn. Polygons that face away from the viewer do not need to be drawn, as they will be obscured by other polygons facing the viewer. This process makes [[Rendering (computer graphics)|rendering]] objects quicker and more efficient by reducing the number of polygons to be drawn.

For example, in a city street scene, there is generally no need to draw the polygons on the sides of the buildings facing away from the [[Virtual camera system|camera]]; they are completely occluded by the sides facing the camera. If multiple surfaces face towards the camera, then additional use of methods such as [[Z-buffering]] or the painter's algorithm may be necessary to ensure the correct surface is rendered. Back-face culling is typically quite a cheap test, only requiring a dot product to be calculated, and so it is often used as a step in the [[Graphics pipeline|graphical pipeline]] that reduces the number of surfaces that need to be considered.

In general, back-face culling can be assumed to produce no visible artifact in a rendered scene if it contains only closed and opaque geometry. In scenes containing transparent polygons, rear-facing polygons may become visible through the process of alpha composition. Back-face culling may also be applied to other problems. For example, in wire-frame rendering, back-face culling can be used to partially address the problem of [[Hidden-line removal|hidden-line removal]], but only for closed convex geometry. Back-face culling can also be applied to flat surfaces other than polygons, for example disks, which have a constant normal vector or extended to patches where the surface normal can be bounded.

A related technique is clipping, which determines whether polygons are within the camera's field of view at all. As clipping is usually more expensive than back-face culling, back-face culling is often applied first. Another similar technique is Z-culling, also known as [[Hidden-surface determination|occlusion culling]], which attempts to skip the drawing of polygons that are covered from the viewpoint by other visible polygons.

In non-realistic renders, certain faces can be culled by whether or not they are visible, rather than facing away from the camera. "Inverted hull" or "front face culling" can be used to simulate outlines or toon shaders without post-processing effects.

## History

Back-face culling has been used since at least the 1970s. It has been used in many video games, including the original 1984 BBC Micro version of the game [[Elite (video game)|Elite]]. By the mid 1990s, many graphics systems could implement back-face culling in hardware.

## Implementation

One method of implementing back-face culling is by discarding all polygons where the dot product of their outward pointing surface normal, , and the line of sight vector, , is greater than or equal to zero:

In the case of rendering a polygon specified by a list of vertices, this might be calculated by

where is the view point, is the first vertex of a triangle and could be calculated as a cross product of two vectors representing sides of the triangle adjacent to

Since cross product is anticommutative, defining the normal in terms of cross product means that the normal direction is dependent on the vertex order (winding):

Consequently, the vertex ordering is usually chosen such that front-facing triangles have clockwise winding, defined as above is the normal directed outward from the object. In this setup, back-face may be regarded as a test of whether the points in the polygon appear in clockwise or counter-clockwise order when projected onto the screen. If the user has specified that front-facing polygons have a clockwise winding, but the polygon projected on the screen has a counter-clockwise winding then it has been rotated to face away from the camera and will not be drawn.

If the points are already in view space, can be assumed to be, the origin, simplifying the above inequality:

It is also possible to use this method in projection space by representing the above inequality as a determinant of a matrix and applying the projection matrix to it.

Another method exists based on reflection parity, which is more appropriate for two dimensions where the surface normal cannot be computed (also known as CCW check).

Let a unit triangle in two dimensions (homogeneous coordinates) be defined as

Then for some other triangle, also in two dimensions,

define a matrix that transforms the unit triangle:

so that:

Discard the triangle if matrix contained an odd number of reflections (facing the opposite way of the unit triangle)

The unit triangle is used as a reference and transformation is used as a trace to tell if vertex order is different between two triangles. The only way vertex order can change in two dimensions is by reflection. Reflection is an example of involutory function (with respect to vertex order), therefore an even number of reflections will leave the triangle facing the same side, as if no reflections were applied at all. An odd number of reflections will leave the triangle facing the other side, as if exactly after one reflection. Transformations containing an odd number of reflections always have a negative scaling factor, likewise, the scaling factor is positive if there are no reflections or even a number of them. The scaling factor of a transformation is computed by determinant of its matrix.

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

- Computer Graphics: Principles and Practice, Addison-Wesley: <https://archive.org/details/computergraphics00fole>
- Non-Photorealism in Interactive Rendering Systems, University of Oxford: <https://jorick.vanderhoeven.ch/assets/files/sketch-shading.pdf>
- A Characterization of Ten Hidden-Surface Algorithms, ACM: <https://dl.acm.org/doi/10.1145/356625.356626>
- How Elite draws solid-looking 3D ships by only drawing visible faces, bbcelite.com: <https://elite.bbcelite.com/deep_dives/back-face_culling.html>
- Hierarchical back-face culling: <https://wwwx.cs.unc.edu/~geom/papers/documents/technicalreports/tr96014.pdf>

---
Text from Wikipedia, "Back-face culling", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1373668580), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
