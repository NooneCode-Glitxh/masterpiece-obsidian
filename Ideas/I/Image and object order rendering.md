---
type: idea
words: 142
sources: 4
source: "https://en.wikipedia.org/w/index.php?oldid=1357689057"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-06-04
made: build.py
aliases:
  - "Image and object order rendering"
---

# Image and object order rendering

In computer graphics, **image order** algorithms iterate over the pixels in the image to be produced, rather than the elements in the scene to be [[Rendering (computer graphics)|rendered]]. **Object order** algorithms are those that iterate over the elements in the scene to be rendered, rather than the pixels in the image to be produced. For typical rendering applications, the scene contains many fewer elements (e.g. geometric primitives) than image pixels. In those cases, object order algorithms are usually most efficient (e.g. [[Rasterisation|scan conversion]] or [[Volume rendering|shear warp]]). But when the scene complexity exceeds that of the image, such as is the case often in [[Volume rendering|volume rendering]], then image order algorithms (e.g., [[Ray tracing (graphics)|ray casting]]) may be more efficient. Some volume-rendering methods do not fit cleanly into either category; for example, shear-warp rendering traverses both the volume and an intermediate image to combine image-order and object-order advantages.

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

- Handbook of Medical Image Processing and Analysis, Elsevier: <https://books.google.com/books?id=AnRPBKb7qHUC&q=%22object+order%22+OR+%22image+order%22&pg=PA789>
- Point-Based Graphics, Elsevier: <https://books.google.com/books?id=9LCQ86u9Sc4C>
- Chapter 7 - Advanced Computer Graphics - VTK Book, VTK / Kitware: <https://book.vtk.org/en/latest/VTKBook/07Chapter7.html>
- Fast Volume Rendering Using a Shear-Warp Factorization of the Viewing Transformation, Stanford University / SIGGRAPH 94: <https://graphics.stanford.edu/papers/shear/shearwarp.pdf>

---
Text from Wikipedia, "Image and object order rendering", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1357689057), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
