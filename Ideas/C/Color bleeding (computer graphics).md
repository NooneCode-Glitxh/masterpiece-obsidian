---
type: idea
words: 64
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=917851751"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2019-09-25
made: build.py
aliases:
  - "Color bleeding (computer graphics)"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d1/Lightsprint-Penumbra-shadows.jpg/500px-Lightsprint-Penumbra-shadows.jpg"
---

# Color bleeding (computer graphics)

![Color bleeding (computer graphics)|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d1/Lightsprint-Penumbra-shadows.jpg/500px-Lightsprint-Penumbra-shadows.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lightsprint-Penumbra-shadows.jpg)*

thumb Color bleeding real time (*Lightsprint* middle-ware)

In computer graphics and 3D rendering, **color bleeding** is the phenomenon in which objects or surfaces are colored by reflection of colored light from nearby surfaces.

This is a visible effect that appears when a scene is rendered with [[Radiosity (computer graphics)|Radiosity]] or full [[Global illumination|global illumination]], or can otherwise be simulated by adding colored lights to a 3D scene.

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
Text from Wikipedia, "Color bleeding (computer graphics)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=917851751), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
