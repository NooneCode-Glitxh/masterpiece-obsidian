---
type: idea
words: 142
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1323084563"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-11-19
made: build.py
aliases:
  - "Vertex normal"
image: "https://upload.wikimedia.org/wikipedia/commons/3/3c/Vertex_normals.png"
---

# Vertex normal

![Vertex normal|360](https://upload.wikimedia.org/wikipedia/commons/3/3c/Vertex_normals.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Vertex_normals.png)*

In the geometry of computer graphics, a **vertex normal** at a vertex of a polyhedron is a directional vector associated with a vertex, intended as a replacement to the true geometric normal of the surface. Commonly, it is computed as the normalized average of the surface normals of the faces that contain that vertex. The average can be weighted for example by the area of the face or it can be unweighted. Vertex normals can also be computed for polygonal approximations to surfaces such as NURBS, or specified explicitly for artistic purposes. Vertex normals are used in [[Gouraud shading]], [[Phong shading]] and other lighting models. Using vertex normals, much smoother shading than flat shading can be achieved; however, without some modifications to topology such as support loops, it cannot produce a sharper edge.

## See also

- [[Specular highlight]]
- [[Per-pixel lighting]]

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

---
Text from Wikipedia, "Vertex normal", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1323084563), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
