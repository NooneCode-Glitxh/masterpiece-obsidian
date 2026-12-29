---
type: idea
words: 706
sources: 7
source: "https://en.wikipedia.org/w/index.php?oldid=1369020811"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-08-12
made: build.py
aliases:
  - "Rasterisation"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f0/Raster_graphic_fish_20x23squares_sdtv-example.png/500px-Raster_graphic_fish_20x23squares_sdtv-example.png"
---

# Rasterisation

![Rasterisation|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f0/Raster_graphic_fish_20x23squares_sdtv-example.png/500px-Raster_graphic_fish_20x23squares_sdtv-example.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Raster_graphic_fish_20x23squares_sdtv-example.png)*

In computer graphics, **rasterisation** (British English) or **rasterization** (American English) is the task of taking an image described in a vector graphics format (shapes) and converting it into a raster image which represents the original image. The rasterized image may then be displayed on a computer display, video display, or printer, or stored in a bitmap file format. Rasterization may refer to the technique of drawing 3D models, or to the conversion of 2D rendering primitives, such as polygons and line segments, into a rasterized format.

## Etymology

The term "rasterisation" comes .

## 2D images

### Line primitives

Bresenham's line algorithm is an example of an algorithm used to rasterize lines.

### Circle primitives

Algorithms such as the midpoint circle algorithm are used to render circles onto a pixelated canvas.

### Triangle rasterization

Polygons are a common representation of digital 3D models. Before rasterization, individual polygons are triangulated - therefore, a typical problem to solve in 3D rasterization is rasterization of a triangle.

Properties that are usually required from triangle rasterization algorithms are that rasterizing two adjacent triangles (i.e. those that share an edge) are:

1. it leaves no 'holes' (non-rasterized pixels) between the triangles, so that the rasterized area is completely filled (just as the surface of adjacent triangles)
1. no pixel is rasterized more than once, i.e. the rasterized triangles don't overlap. This is to guarantee that the result doesn't depend on the order in which the triangles are rasterized. Overdrawing pixels can also mean wasting computing power on pixels that would be overwritten.

This leads to establishing **rasterization rules** to guarantee the above conditions. One set of such rules is called a **top-left rule**, which states that a pixel is rasterized if and only if

1. its center lies completely inside the triangle, or
1. its center lies exactly on the triangle edge (or multiple edges in case of corners) – that is (or, in case of corners, all are), either the *top* or *left* edge.

A *top* edge is an edge that is exactly horizontal and lies above other edges, and a *left* edge is a non-horizontal edge that is on the left side of the triangle.

This rule decides which triangle a pixel on a boundary belongs to. It is implemented by Direct3D and OpenGL (although the specification here only requires a consistent rule).

## 3D images

Rasterization is one of the typical techniques of rendering 3D models. Compared with other rendering techniques such as [[Ray tracing (graphics)|ray tracing]], rasterization is extremely fast and therefore used in most realtime 3D engines. However, rasterization is simply the process of computing the mapping from scene geometry to pixels and does not prescribe a particular way to compute the color of those pixels. The specific color of each pixel is assigned by a pixel shader (which in modern GPUs is completely programmable). Shading may take into account physical effects such as light position, their approximations or purely artistic intent.

The process of rasterizing 3D models onto a 2D plane for display on a computer screen ("screen space") is often carried out by fixed function (non-programmable) hardware within the [[Graphics pipeline|graphics pipeline]]. This is because there is no motivation for modifying the techniques for rasterization used at render time and a special-purpose system allows for high efficiency.

## Quality

The quality of rasterization can be improved by antialiasing, which creates "smooth" edges. Sub-pixel precision is a method which takes into account positions on a finer scale than the pixel grid and can produce different results even if the endpoints of a primitive fall into same pixel coordinates, producing smoother movement animations. Simple or older hardware, such as PlayStation 1, lacked sub-pixel precision in 3D rasterization.

## See also

- Font rasterization
- Sub-pixel resolution
- Image tracing
- [[Hidden-surface determination]]
- Bresenham's line algorithm for a typical method in rasterization
- [[Scanline rendering]] for line-by-line rasterization
- [[Rendering (computer graphics)]] for more general information
- [[Graphics pipeline]] for rasterization in commodity graphics hardware
- Raster image processor for 2D rasterization in printing systems
- Raster to vector for conversion in the opposite direction
- Triangulated irregular network, a vector source for topography data, often rasterized as a (raster) digital elevation model.
- Display list
- Spatial anti-aliasing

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

- GIS: A Computer Science Perspective, CRC Press: <https://books.google.com/books?id=duT2fcnQeJMC&pg=PA232>
- Programming ArcObjects with VBA: A Task-Oriented Approach, Second Edition, CRC Press: <https://books.google.com/books?id=1DOY9xuxcosC&pg=PA91>
- Rasterization Rules (Direct3D 9), Microsoft Docs: <https://docs.microsoft.com/en-us/windows/win32/direct3d9/rasterization-rules>
- Rasterization Rules (DirectX11): <https://learn.microsoft.com/en-gb/windows/win32/direct3d11/d3d10-graphics-programming-guide-rasterizer-stage-rules#triangle-rasterization-rules-without-multisampling>
- OpenGL 4.6: <https://www.khronos.org/registry/OpenGL/specs/gl/glspec46.core.pdf>
- Rasterization: a Practical Implementation, www.scratchapixel.com: <https://www.scratchapixel.com/lessons/3d-basic-rendering/rasterization-practical-implementation/overview-rasterization-algorithm.html>
- PlayStation rasterization issues, Libretro: <https://www.libretro.com/index.php/mednafenbeetle-psx-pgxp-arrives/#more-45256>

---
Text from Wikipedia, "Rasterisation", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1369020811), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
